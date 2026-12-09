"""MP and PE answer files must grade on content, not on the header row.

A student who rebuilds an answer CSV in Excel often retypes the header
("Media File" for "Media", "Decision" for "Authorized"), and Import-Csv then
exposes no property under the seeded name, so correct answers were reported as
blank. Both verifiers now read answer files through Import-LabCsv, which
restores the seeded column names from an alias list; these tests pin that in
place.
"""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def script(role):
    tasks = yaml.safe_load((ROOT / "roles" / role / "tasks" / "main.yml").read_text())
    return "\n".join(
        task["ansible.windows.win_powershell"]["script"]
        for task in tasks
        if "ansible.windows.win_powershell" in task
    )


MP = script("verify_mp_dc")
PE = script("verify_pe_dc")


def normalize(name):
    return re.sub(r"[^A-Za-z0-9]", "", name).lower()


def aliases(text, variable):
    """The alias list of a `$variable = @{ Canonical = @('A', 'B') }` block."""
    block = re.search(r"\$%s = @\{(.*?)\n\}" % variable, text, re.S)
    assert block, "no %s alias map" % variable
    found = {}
    for canonical, values in re.findall(r"(\w+) = @\((.*?)\)", block.group(1)):
        found[canonical] = [normalize(v) for v in re.findall(r"'([^']+)'", values)]
    return found


class AnswerHeaderAliasTests(unittest.TestCase):
    def test_both_verifiers_read_answer_files_through_import_labcsv(self):
        for text in (MP, PE):
            self.assertIn("function Import-LabCsv", text)
            # Every answer file is read through the alias-aware importer.
            self.assertNotRegex(text, r"Import-Csv \$\w+Path")

    def test_import_labcsv_matches_headers_without_case_or_punctuation(self):
        for text in (MP, PE):
            self.assertIn("-replace '[^A-Za-z0-9]', ''", text)
            self.assertIn("ToLowerInvariant()", text)
            # A seeded header always wins over an alias.
            self.assertIn("if ($row.PSObject.Properties[$canonical]) { continue }", text)

    def test_the_headers_that_failed_pod04_now_resolve(self):
        self.assertIn("mediafile", aliases(MP, "mediaAliases")["Media"])
        decision = aliases(PE, "decisionAliases")
        self.assertIn("event", decision["EventId"])
        self.assertIn("decision", decision["Authorized"])
        self.assertIn("discrepancy", aliases(PE, "discrepancyAliases")["DiscrepancyId"])

    def test_every_graded_column_has_an_alias_entry(self):
        for text, variable, columns in (
            (MP, "mediaAliases", ("Media", "Classification", "Evidence")),
            (MP, "sanitizationAliases", ("MediaId", "Method", "Result", "Disposition", "SanitizedBy", "Date")),
            (MP, "dispositionAliases", ("AssetId", "Decision", "DriveSerial", "CertificateId", "Rationale")),
            (PE, "reviewAliases", ("SubjectId", "Finding", "RequiredAction")),
            (PE, "decisionAliases", ("EventId", "Authorized", "Reason")),
            (PE, "escortAliases", ("VisitorId", "Finding", "RequiredAction", "Evidence")),
            (PE, "visitorAliases", ("TemporaryBadgeId", "EscortId", "SignIn", "SignOut", "BadgeReturned")),
            (PE, "discrepancyAliases", ("DiscrepancyId", "SourceEvent", "Finding", "RequiredAction")),
            (PE, "inventoryAliases", ("BadgeId", "Status", "EmployeeId")),
            (PE, "incidentAliases", ("LostBadgeId", "PostLossEventId", "ContainmentAction", "ReplacementBadgeId", "ReportedBy", "Summary")),
        ):
            found = aliases(text, variable)
            for column in columns:
                self.assertIn(column, found, "%s is missing %s" % (variable, column))

    def test_seeded_templates_still_use_the_canonical_headers(self):
        for template, column in (
            ("mp/MediaClassificationResponses.csv.j2", "Media"),
            ("pe/PE-M1-L2_AccessDecision.csv.j2", "EventId"),
            ("pe/PE-M3-L1_DiscrepancyReview.csv.j2", "DiscrepancyId"),
        ):
            header = (ROOT / "templates" / template).read_text().splitlines()[0]
            self.assertEqual(header.split(",")[0], column)


if __name__ == "__main__":
    unittest.main()
