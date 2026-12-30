#!/usr/bin/env python3
"""Reflect reviewed country statuses on main in the existing #24 tracker."""
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

from spec_readiness import EARLY, MATURE, status

REPOSITORY = "okavang0/Okavango"
TRACKER = 24
TITLE = "[Coordination]: Seven-country research tracker (ID types & compliance)"
START = "<!-- country-spec-status:start -->"
END = "<!-- country-spec-status:end -->"
HEADING = "## Country checklist"
# The tracker covers the seven approved countries. Future additions require
# governance approval. Existing research issues remain linked, not auto-closed.
COUNTRIES = (
    ("ng", "🇳🇬 Nigeria", "#5, #27"),
    ("ke", "🇰🇪 Kenya", "#8, #10"),
    ("za", "🇿🇦 South Africa", "#1, #28, #29"),
    ("bw", "🇧🇼 Botswana", "#9, #11"),
    ("ug", "🇺🇬 Uganda", "#30, #31"),
    ("gh", "🇬🇭 Ghana", "#39, #33"),
    ("ci", "🇨🇮 Côte d'Ivoire", "#72, #127, #13"),
)
ICONS = {"not started": "🔴", "researching": "🟡", "spec done": "🟢",
         "implementing": "🔵", "validators + adapters shipped": "✅"}
LEGACY = """- [x] 🇳🇬 **Nigeria** — ID types (#5), compliance (#27).
- [x] 🇰🇪 **Kenya** — ID types (#8) and compliance (#10).
- [x] 🇿🇦 **South Africa** — ID types (#28) and compliance (#29), building on the completed initial research (#1).
- [ ] 🇧🇼 **Botswana** — complete ID types (#9) and compliance (#11).
- [ ] 🇺🇬 **Uganda** — ID types (#30) remain open; compliance (#31) is closed.
- [x] 🇬🇭 **Ghana** — ID types (#39), compliance (#33).
- [ ] 🇨🇮 **Côte d'Ivoire** — country and provider baseline merged (#127); onboarding (#72); Spec done assessment pending.

Checked boxes indicate the original ID-types and compliance issues are closed for the original six countries, not that every open question is resolved. Côte d'Ivoire was onboarded in #127 following approval Discussion #103 and remains researching pending its milestone assessment. Coordinate provider research with #13 rather than repeating it: Botswana #74, Ghana #77, Uganda #76, Côte d'Ivoire #127."""


def read_statuses(root):
    result = {}
    for code, _, _ in COUNTRIES:
        doc = (root / "countries" / code / "README.md").read_text(encoding="utf-8")
        selected = status(doc)
        if (sum(line.startswith("> **Status:**") for line in doc.splitlines()) != 1
                or selected not in EARLY | MATURE):
            raise ValueError(f"Invalid or ambiguous status for {code}; no tracker update.")
        result[code] = selected
    return result


def render(statuses):
    lines = [
        START,
        "Automatically synchronized from the reviewed country READMEs on `main`.",
        "A checked box means Spec done or a later milestone; it does not mean",
        "every research issue is closed or that live verification is available.",
        "Do not edit these boxes manually. The normal status-change PR process",
        "remains the source of truth.",
        "",
    ]
    for code, name, refs in COUNTRIES:
        selected = statuses[code]
        mark = "x" if selected in MATURE else " "
        url = f"https://github.com/{REPOSITORY}/blob/main/countries/{code}/README.md"
        lines.append(f"- [{mark}] [{name}]({url}) — {ICONS[selected]} {selected} "
                     f"(original research: {refs}).")
    lines += [
        "",
        "Coordinate provider research with #13 rather than repeating it:",
        "Botswana #74, Ghana #77, Uganda #76, Côte d'Ivoire #127.",
        END,
    ]
    return "\n".join(lines)


def normalized_boxes(text):
    return re.sub(r"(?m)^- \[[ xX]\]", "- [ ]", text)


def update_body(body, statuses):
    block = render(statuses)
    # The old instruction contradicts the automated checklist. Update only the
    # exact legacy sentence, and leave unrelated prose and acceptance boxes.
    body = body.replace(
        "The maintainer can check off each country's progress as its research is reviewed and merged.",
        "Country milestone checkboxes are synchronized from reviewed status changes on main.",
        1,
    )
    if START in body or END in body:
        if body.count(START) != 1 or body.count(END) != 1:
            raise ValueError("Missing or duplicate tracker markers; refusing to edit.")
        start, end = body.index(START), body.index(END)
        if end < start:
            raise ValueError("Reversed tracker markers; refusing to edit.")
        return body[:start] + block + body[end + len(END):]

    # One-time migration. Only replace the exact reviewed legacy section
    # (allow its manually checked boxes to change); preserve everything else.
    pattern = re.compile(r"(?m)^" + re.escape(HEADING) +
                         r"\n\n([\s\S]*?)(?=\n\n## |\Z)")
    matches = list(pattern.finditer(body))
    if len(matches) != 1:
        raise ValueError("Cannot uniquely locate legacy country checklist.")
    old = matches[0]
    if normalized_boxes(old.group(1)) != normalized_boxes(LEGACY):
        raise ValueError("Legacy checklist changed; review migration before editing.")
    return body[:old.start(1)] + block + body[old.end(1):]


def api(path, payload=None):
    root = os.environ.get("GITHUB_API_URL", "https://api.github.com")
    headers = {
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = Request(root + path, data=data, headers=headers,
                      method="PATCH" if payload is not None else "GET")
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def sync(root):
    if (os.environ["GITHUB_REPOSITORY"].lower() != REPOSITORY.lower()
            or os.environ["GITHUB_REF"] != "refs/heads/main"):
        raise ValueError("Tracker synchronization requires the Okavango main branch.")
    statuses = read_statuses(root)
    path = f"/repos/{REPOSITORY}/issues/{TRACKER}"
    issue = api(path)
    if issue.get("title") != TITLE or "pull_request" in issue:
        raise ValueError("Unexpected tracker identity; refusing to edit.")
    if issue["state"] != "open":
        print("Tracker is closed; leaving it unchanged.")
        return
    body = issue["body"]
    updated = update_body(body, statuses)
    if updated == body:
        print("Country tracker is already up to date.")
        return
    # Avoid overwriting issue edits observed while rendering. GitHub's issue
    # endpoint does not offer a documented atomic body compare-and-swap.
    latest = api(path)
    if (latest.get("body") != body or latest.get("state") != "open"
            or latest.get("title") != TITLE or "pull_request" in latest):
        raise RuntimeError("Tracker changed during synchronization; retry safely.")
    api(path, {"body": updated})
    print("Updated #24 from merged country milestones.")


if __name__ == "__main__":
    sync(Path("."))
