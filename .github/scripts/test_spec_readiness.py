"""Unit tests for country readiness lint (synthetic documentation only)."""
import unittest

from spec_readiness import assess, attestation, gap_register, status

SRC = "[source](https://example.com)"
DOC = """# Example
> **Status:** 🔴 not started · 🟡 researching · 🟢 **spec done**
## 1. ID types
| ID | Issuer | Format | Checksum | Docs |
| --- | --- | --- | --- | --- |
| ID | Office | Unknown | Unknown | [source][ref] |
## 2. Verification providers
[Research](providers.md)
| Provider | Types | Sandbox | Docs |
| --- | --- | --- | --- |
| Example | ID | Yes | [source][ref] |
## 3. Payment rails
| Rail | Operator | Cross-border | Docs |
| --- | --- | --- | --- |
| Transfer | Example | Unknown | [source][ref] |
## 4. Compliance
Data protection law, regulator, consent and retention: [source][ref].
## 5. Open questions
| Gap | Spec impact | Tracking issue | Implementation impact |
| --- | --- | --- | --- |
| Format unknown | Non-blocking | #12 | Defer format validation |

[ref]: https://example.com
"""
PROVIDERS = """## Example KYC providers
| Provider | Countries | ID | Sandbox | Solo | Signup | Docs |
| --- | --- | --- | --- | --- | --- | --- |
| Example | XX | ID | Yes | Unknown | Unknown | [source](https://example.com) |
## Example Payment providers
| Provider | Countries | Rails | Sandbox | Solo | Signup | Docs |
| --- | --- | --- | --- | --- | --- | --- |
| Example | XX | Transfer | Yes | Unknown | Unknown | [source](https://example.com) |
"""
BODY = """## Spec done: xx
- [x] ID types: section 1
- [x] Verification providers: provider baseline
- [x] Payment rails: section 3
- [x] Compliance: section 4
- [x] Open questions: issue #12
- [x] Evidence and completeness: source links reviewed
- [x] Engineering handoff: defer unknown format
"""


class ReadinessTests(unittest.TestCase):
    def test_complete_fixture(self):
        self.assertTrue(all(assess(DOC, PROVIDERS).values()))

    def test_empty_rails(self):
        changed = DOC.replace("| Transfer | Example | Unknown | [source][ref] |", "| | | | |")
        self.assertFalse(assess(changed, PROVIDERS)["Payment rails table"])

    def test_missing_reference(self):
        self.assertFalse(assess(DOC.replace("[ref]: https://example.com", ""), PROVIDERS)["ID types table"])

    def test_missing_provider_baseline(self):
        self.assertFalse(assess(DOC, "")["Provider baseline"])

    def test_blocking_gap(self):
        self.assertFalse(gap_register(DOC.replace("Non-blocking", "Blocking")))

    def test_untracked_gap(self):
        self.assertFalse(gap_register(DOC.replace("#12", "TBD")))

    def test_bad_status(self):
        self.assertIsNone(status(DOC.replace("**spec done**", "spec done")))

    def test_status_promotion_attestation(self):
        self.assertTrue(attestation(BODY, "xx"))
        self.assertFalse(attestation(BODY.replace("[x] Compliance", "[ ] Compliance"), "xx"))
        self.assertFalse(attestation(BODY.replace("section 4", "<evidence>"), "xx"))
        self.assertFalse(attestation(BODY, "zz"))

    def test_placeholder_compliance(self):
        changed = DOC.replace("Data protection law, regulator, consent and retention: [source][ref].",
                              "- **Data protection law:**\n- **Regulator:**\n- **Consent requirements:**\n- **Data retention rules:**")
        self.assertFalse(assess(changed, PROVIDERS)["Compliance baseline"])


if __name__ == "__main__":
    unittest.main()
