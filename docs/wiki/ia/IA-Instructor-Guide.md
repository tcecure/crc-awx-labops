# IA instructor guide

## What students struggle with

- **M2-L1** is the hardest lab in the family: the student must create the service
  account, grant it *log on as a batch job*, and set the task's principal.
  Failures usually read as "task running as `PXX-j.smith`" — the account was made
  but the task was never retargeted.
- **M1-L2 needs three things**, as in AC L2.3: disabled, stripped, moved. The
  reason string names what is missing.
- **M3-L2 is local policy on the session host**, not the domain policy. A student
  editing the Default Domain Policy will not pass and should not be able to.
- **Evidence alongside the change.** M1-L1, M3-L1, M3-L3, M4-L1 and M4-L3 all
  want a record as well as the change; the directory half alone does not pass.
- **M4-L3** must remove the password from the script. Leaving it commented out
  still counts as present.

## Triage

1. `Get-ADUser -Identity P04-tom.davis -Properties Enabled, MemberOf, DistinguishedName`
2. `Get-ChildItem C:\CyberLab\Pod04\IA-Artifacts\ | Select-Object Name, Length`
3. If M3-L2 says no host state was collected, run **Sync Pod Evidence** first.

Students are local administrators on their own member server only. If a student
asks for rights on a domain controller, the answer is no — the lab does not need
them.
