#!/usr/bin/env python3
"""Report country-spec readiness; enforce structural checks on completed specs.

This is a documentation lint, not a legal, source-quality or approval verifier.
Run locally for a report: python3 .github/scripts/spec_readiness.py
"""
import argparse
import json
import os
import re
import subprocess
from pathlib import Path

EARLY = {"not started", "researching"}
MATURE = {"spec done", "implementing", "validators + adapters shipped"}
SECTION = re.compile(r"^##\s+([1-5])\.\s+(.+)$", re.M)
HEADINGS = (r"id types?", r"verification providers", r"payment rails",
            r"compliance", r"open questions")
COUNTRY = re.compile(r"^countries/([a-z]{2})/README\.md$")
ISSUE = re.compile(r"(?:^|\s|[\[(])#([1-9]\d*)\b|https://github\.com/okavang0/Okavango/issues/[1-9]\d*\b", re.I)
LABELS = ("ID types", "Verification providers", "Payment rails", "Compliance",
          "Open questions", "Evidence and completeness", "Engineering handoff")
GAP_HEADER = ["gap", "spec impact", "tracking issue", "implementation impact"]


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def read_at(ref, path):
    result = subprocess.run(["git", "show", f"{ref}:{path}"],
                            text=True, capture_output=True)
    return result.stdout if result.returncode == 0 else ""


def status(text):
    line = next((line for line in text.splitlines()
                 if line.startswith("> **Status:**")), "")
    selected = re.findall(r"\*\*([^*]+)\*\*", line)[1:]
    return selected[0].strip().lower() if len(selected) == 1 else None


def sections(text):
    matches = list(SECTION.finditer(text))
    result = {}
    for i, match in enumerate(matches):
        number = int(match[1])
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        if number in result or not re.fullmatch(HEADINGS[number - 1], match[2].strip(), re.I):
            return {}
        result[number] = text[match.end():end]
    return result if list(result) == [1, 2, 3, 4, 5] else {}


def cells(line):
    if not line.strip().startswith("|"):
        return []
    return [v.strip() for v in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def tables(text):
    lines = text.splitlines()
    for index in range(len(lines) - 1):
        header = cells(lines[index])
        delim = cells(lines[index + 1])
        if not header or len(header) != len(delim) or not all(
                re.fullmatch(r":?-{3,}:?", cell) for cell in delim):
            continue
        rows = []
        for row in lines[index + 2:]:
            values = cells(row)
            if not values:
                break
            rows.append(values)
        yield header, rows


def has_source(text, full):
    if re.search(r"https?://[^\s<>)\]]+", text):
        return True
    for label in re.findall(r"\[[^\]]+\]\[([^\]]+)\]", text):
        if re.search(r"^\s*\[" + re.escape(label) + r"\]:\s*<?https?://",
                     full, re.M | re.I):
            return True
    return False


def nonblank(value):
    return bool(value.strip(" *\x60-")) and value.strip().lower() not in {
        "tbd", "todo", "n/a", "unknown", "placeholder"}


def sourced_table(text, full, min_columns):
    for header, rows in tables(text):
        if len(header) < min_columns or not rows:
            continue
        if all(len(row) >= min_columns and nonblank(row[0]) and all(cell.strip() for cell in row[1:min_columns - 1])
               and (has_source(row[-1], full) or "needs-source" in row[-1].lower())
               for row in rows) and any(has_source(row[-1], full) for row in rows):
            return True
    return False


def provider_baseline(text):
    headings = list(re.finditer(r"^##\s+(.+)$", text, re.M))
    found = set()
    for index, match in enumerate(headings):
        title = match[1].lower()
        kind = ("kyc" if "kyc" in title and "provider" in title else
                "payment" if "payment" in title and "provider" in title else None)
        if kind:
            end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
            if sourced_table(text[match.end():end], text, 6):
                found.add(kind)
    return found == {"kyc", "payment"}


def gap_register(section):
    for header, rows in tables(section):
        if [x.lower() for x in header] != GAP_HEADER or not rows:
            continue
        # Explicit no-gaps declaration is allowed, but remains a human attestation.
        if len(rows) == 1 and [x.lower() for x in rows[0]] == [
                "none identified", "none", "none", "none"]:
            return True
        return all(len(row) == 4 and nonblank(row[0])
                   and row[1].lower() == "non-blocking"
                   and ISSUE.search(row[2]) and nonblank(row[3]) for row in rows)
    return False


def assess(document, providers):
    s = sections(document)
    comp = s.get(4, "")
    terms = ("law", "regulator", "consent", "retention")
    compliance = (all(re.search(term, comp, re.I) for term in terms)
                  and has_source(comp, document)
                  and not re.search(r"^\s*[-*]\s+\*\*(?:Data protection law|(?:Data protection )?Regulator|Consent requirements|Data retention rules|Sources):\*\*[ \t]*$", comp, re.M)
                  and not re.search(r"official gazette link to be added|add official gazette link before merge",
                                    comp, re.I))
    return {
        "Status label": status(document) in EARLY | MATURE,
        "Five ordered sections": bool(s),
        "ID types table": sourced_table(s.get(1, ""), document, 5),
        "Provider baseline": (bool(re.search(r"\]\((?:\./)?providers\.md(?:#[^)]*)?\)", s.get(2, "")))
                              and provider_baseline(providers)),
        "Payment rails table": sourced_table(s.get(3, ""), document, 4),
        "Compliance baseline": compliance,
        "Tracked non-blocking gaps": gap_register(s.get(5, "")),
    }


def attestation(body, code):
    match = re.search(r"^##\s+Spec done:\s*" + re.escape(code) + r"\s*$",
                      body, re.M | re.I)
    if not match:
        return False
    section = re.split(r"^##\s+", body[match.end():], maxsplit=1, flags=re.M)[0]
    for label in LABELS:
        line = re.search(r"^\s*-\s+\[[xX]\]\s+" + re.escape(label)
                         + r":[ \t]*(\S.*)$", section, re.M | re.I)
        if not line or not nonblank(line[1]) or line[1].startswith("<"):
            return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="PR base commit for enforcing changed specs")
    parser.add_argument("--head", default="HEAD", help="Commit to inspect without checking it out")
    parser.add_argument("--event", type=Path, help="GitHub pull_request event JSON")
    args = parser.parse_args()
    body = ""
    if args.event:
        body = json.loads(args.event.read_text()).get("pull_request", {}).get("body") or ""
    paths = git("ls-tree", "-r", "--name-only", args.head).splitlines()
    codes = {m[1] for path in paths if (m := COUNTRY.fullmatch(path))}
    changed = set()
    if args.base:
        for path in git("diff", "--name-only", "--no-renames", args.base, args.head, "--", "countries").splitlines():
            match = re.match(r"countries/([a-z]{2})/(?:README|providers)\.md$", path)
            if match:
                changed.add(match[1])
                codes.add(match[1])
    rows = ["# Country specification readiness", "",
            "Structural indicators only; source accuracy, scope, and approval require human review.", "",
            "| Country | Status | Structural checks | Missing / review needed | Enforcement |",
            "| --- | --- | --- | --- | --- |"]
    errors = []
    for code in sorted(codes):
        path = f"countries/{code}/README.md"
        doc = read_at(args.head, path)
        current = status(doc)
        prior = status(read_at(args.base, path)) if args.base else None
        providers = read_at(args.head, f"countries/{code}/providers.md")
        results = assess(doc, providers)
        missing = [name for name, ok in results.items() if not ok]
        enforce = bool(args.base and code in changed and current in MATURE)
        if args.base and code in changed and (current not in EARLY | MATURE):
            errors.append(f"{code}: missing or invalid selected country status")
        promotion = enforce and prior not in MATURE
        if promotion and not attestation(body, code):
            missing.append("PR evidence checklist")
        if enforce and missing:
            errors.append(f"{code}: " + ", ".join(missing))
        resolved = sum(results.values())
        display = current if current in EARLY | MATURE else "invalid / missing"
        rows.append(f"| {code} | {display} | {resolved}/{len(results)} | "
                    f"{', '.join(missing) or 'None structurally detected'} | "
                    f"{'Required' if enforce else 'Advisory'} |")
    rows.extend(["", "Normal research is not blocked by incomplete sections. "
                 "A promotion or change to a completed specification must pass the structural gate.",
                 "A green check is not Spec done approval; a maintainer must review the evidence."])
    report = "\n".join(rows) + "\n"
    print(report)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as out:
            out.write(report)
    for error in errors:
        print(f"::error::{error}")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
