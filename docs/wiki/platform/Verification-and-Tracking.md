# Verification and tracking

Labs are graded from live state, not from self-reporting. AWX runs one verify job
per family roughly every 30 minutes; each job writes a per-pod, per-lab
`completed` flag with a human-readable reason, which the training tracker
(<https://training.digitalrcc.com>) and the portal both read.

## The pipeline

```
student works in PODXX-SRV / pfSense
      │
      ├─ Sync Pod Evidence  ──► HostState + artifact mirror readable by the verifier
      │
      ▼
Verify CMMC <FAM>  ──► completed/reason per lab ──► training tracker ──► portal progress
      │
      ▼
Auto-Advance Families ──► seeds the next family for that pod only ──► certificate after all 57
```

Family order is **AC → IA → SI → SC → MP → PE** (12 + 12 + 12 + 12 + 3 + 6 = 57
labs). See [Auto-Advance-Families](../Auto-Advance-Families.md).

## What the verifiers read

| Family | Checked on | Nature of the check |
| --- | --- | --- |
| AC | DC (AD objects) + session host files | Account/group/OU state, plus `Lab4-2`/`Lab4-3` evidence files |
| IA | DC (AD objects, policy) + session host (scheduled task) | Real directory state; a few labs also want a short evidence file |
| SI | Session host files | Analysis worksheets, 50–100 byte minimum so a stub does not pass |
| SC | pfSense `config.xml` + session host files | Live ruleset, plus the student's own records |
| MP | Session host files + the VHDX volume itself | Classification answers, log/certificate rows, and a genuinely recreated volume |
| PE | Session host files | Seeded CSV/TXT records completed with the right findings |

## File naming is exact

Completion records are matched by name, and a near miss reads as "not found".
Four separate student support emails in Cohort 6 were caused by this.

- The separator before `Completed` is an **underscore**: `SI-M1-L1_Completed.txt`,
  not `SI-M1-L1-Completed.txt`.
- Seeded answer files keep their seeded column headers. Rebuilding
  `MediaClassificationResponses.csv` with a `Media File` column instead of `Media`
  makes the grader read no answers at all.
- Save as **All Files** in Notepad so a `.csv` does not become `.csv.txt`.

## Reading a failure

Reasons are written for staff and students, e.g.
`PASS:RulesClean | SC-M3-L1_Completed.(txt/csv) not found` or
`volume identity is unchanged; recreate and format the volume rather than
deleting files`. Quote the reason to the student rather than "it failed".

## Running a verify by hand

```bash
ansible-playbook playbooks/verify-cmmc-sc.yml -i inventories/prod.ini
ansible-playbook playbooks/verify-cmmc-sc.yml -e lab_id=M1-L2
```

Reset playbooks are `playbooks/reset-<fam>-labs.yml`; seeds are
`playbooks/seed-cmmc-<fam>.yml`. Both are per-pod (`-e pods=4`).
