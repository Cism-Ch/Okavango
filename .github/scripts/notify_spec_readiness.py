#!/usr/bin/env python3
"""Notify trusted country leads after a PR readiness workflow completes.

Never checkout or execute a PR's code or download its artifacts. Recompute
the advisory report with the trusted default-branch script and read Git
objects only. Comment at most once per completed run attempt.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LEAD = re.compile(
    r"^\|\s*[^|]+ lead\s*\|\s*@([A-Za-z0-9][A-Za-z0-9-]{0,38})\s*\|\s*\x60countries/([a-z]{2})\x60\s*\|",
    re.M | re.I,
)
CONCLUSIONS = {"success", "failure", "cancelled", "timed_out", "skipped",
               "neutral", "action_required", "stale", "startup_failure"}


def leads(text):
    return {code: user for user, code in LEAD.findall(text)}


def matches_run(pr, run, repo):
    head = pr.get("head") or {}
    base = pr.get("base") or {}
    return (
        pr.get("state") == "open"
        and (base.get("repo") or {}).get("full_name", "").lower() == repo.lower()
        and (head.get("repo") or {}).get("id") == (run.get("head_repository") or {}).get("id")
        and head.get("ref") == run.get("head_branch")
        and run.get("head_sha") in {head.get("sha"), pr.get("merge_commit_sha")}
        and bool(run.get("head_sha"))
    )


def marker(run):
    return f"<!-- spec-readiness-run:{int(run['id'])}:{int(run.get('run_attempt', 1))} -->"


def ready_codes(report):
    return re.findall(r"^\| ([a-z]{2}) \| (?:not started|researching) \| 7/7 \|", report, re.M)


def api(path, payload=None):
    root = os.environ.get("GITHUB_API_URL", "https://api.github.com")
    headers = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
               "Accept": "application/vnd.github+json",
               "X-GitHub-Api-Version": "2022-11-28"}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    request = Request(root + path, data=data, headers=headers)
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def locate_pr(run, repo):
    # Fork-originated workflow runs may have an empty pull_requests array.
    numbers = {int(item["number"]) for item in run.get("pull_requests", []) if item.get("number")}
    if not numbers:
        origin = run.get("head_repository") or {}
        owner = (origin.get("owner") or {}).get("login")
        branch = run.get("head_branch")
        if not owner or not branch:
            return None
        query = urlencode({"state": "open", "head": f"{owner}:{branch}", "per_page": 100})
        numbers = {int(item["number"]) for item in api(f"/repos/{repo}/pulls?{query}")}
    candidates = [api(f"/repos/{repo}/pulls/{number}") for number in sorted(numbers)]
    matches = [pr for pr in candidates if matches_run(pr, run, repo)]
    return matches[0] if len(matches) == 1 else None


def already_notified(repo, number, tag):
    for page in range(1, 101):
        comments = api(f"/repos/{repo}/issues/{number}/comments?per_page=100&page={page}")
        if any((c.get("user") or {}).get("login") == "github-actions[bot]"
               and tag in (c.get("body") or "") for c in comments):
            return True
        if len(comments) < 100:
            return False
    raise RuntimeError("Too many comments to safely determine notification uniqueness")


def recompute(pr):
    number = int(pr["number"])
    # Fetch the merge object into the trusted checkout's object database only.
    # It is never checked out. Confirm that both parents match the current PR.
    subprocess.run(["git", "fetch", "--no-tags", "--no-recurse-submodules",
                    "origin", f"refs/pull/{number}/merge"], check=True)
    line = subprocess.check_output(["git", "rev-list", "--parents", "-n", "1", "FETCH_HEAD"], text=True)
    merge, *parents = line.split()
    if parents != [pr["base"]["sha"], pr["head"]["sha"]]:
        raise RuntimeError("PR changed during assessment")
    with tempfile.TemporaryDirectory() as directory:
        event = Path(directory) / "event.json"
        event.write_text(json.dumps({"pull_request": {"body": pr.get("body")}}))
        env = os.environ.copy()
        env.pop("GITHUB_TOKEN", None)
        env.pop("GITHUB_STEP_SUMMARY", None)
        result = subprocess.run([sys.executable, ".github/scripts/spec_readiness.py",
                                 "--head", merge, "--base", parents[0], "--event", str(event)],
                                capture_output=True, text=True, env=env)
    if result.returncode not in (0, 1) or not result.stdout.startswith("# Country specification readiness"):
        raise RuntimeError("Trusted recomputation did not produce a report")
    return "\n".join(line for line in result.stdout.splitlines()
                     if not line.startswith("::error::"))


def main():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    run = event["workflow_run"]
    repo = os.environ["GITHUB_REPOSITORY"]
    if (run.get("event") != "pull_request"
            or run.get("path", "").split("@")[0] != ".github/workflows/spec-readiness.yml"
            or (run.get("repository") or {}).get("full_name", "").lower() != repo.lower()):
        print("Not a readiness PR workflow run; skipping.")
        return
    pr = locate_pr(run, repo)
    if not pr:
        print("No unique current open PR for this run; skipping stale or ambiguous notification.")
        return
    number = int(pr["number"])
    tag = marker(run)
    if already_notified(repo, number, tag):
        print("Run attempt already reported.")
        return
    owners = leads(Path("MAINTAINERS.md").read_text())
    mentions = " ".join("@" + user for user in sorted(set(owners.values())))
    conclusion = run.get("conclusion")
    if conclusion not in CONCLUSIONS:
        conclusion = "unknown"
    report = ""
    try:
        report = recompute(pr)
    except (subprocess.CalledProcessError, RuntimeError):
        print("Could not safely recompute this PR snapshot.")
    # Recheck immediately before sending. Do not attribute a stale run to a new head.
    latest = api(f"/repos/{repo}/pulls/{number}")
    if not matches_run(latest, run, repo) or latest["base"]["sha"] != pr["base"]["sha"] or latest.get("body") != pr.get("body"):
        print("PR changed before notification; skipping stale report.")
        return
    ready = ready_codes(report)
    text = [
        tag, "## Country spec readiness update",
        f"Completed check: **{conclusion}** ([Actions run](https://github.com/{repo}/actions/runs/{int(run['id'])})).",
        "", f"Country leads: {mentions or 'See MAINTAINERS.md.'}", "",
    ]
    if report:
        text += [report, ""]
        if ready:
            text += ["**Eligible for a human assessment (structural checks only):**",
                     ", ".join(code.upper() + (" — @" + owners[code] if code in owners else "")
                               for code in ready),
                     "Please review all eight criteria and submit a separate status-change PR if satisfied.", ""]
        else:
            text += ["No researching country passed all structural checks in this report.", ""]
    else:
        text += ["A fresh report could not be safely recomputed. Review the linked check; no readiness claim is made.", ""]
    text += ["This notification is advisory, not a country promotion or approval."]
    api(f"/repos/{repo}/issues/{number}/comments", {"body": "\n".join(text)})
    print("Country leads notified on the current PR.")


if __name__ == "__main__":
    main()
