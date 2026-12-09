# AC instructor guide

## What students struggle with

- **Disable vs delete.** L1.1 and L2.3 want the account disabled and retained.
  A deleted account reads as "not found", which is a fail, not a pass.
- **Group removal is not OU movement.** L2.3 needs all three: disabled, stripped,
  moved. The reason string names whichever part is missing.
- **L4.1 has two valid answers.** Disabled *or* an expiration date passes.
- **Evidence files must contain real data.** L4.3 explicitly fails while
  `enabled_users.csv` still reads `placeholder`, and fails on *any* empty file in
  the folder, including stray ones the student created.
- **Pasting from the PDF.** PowerShell errors like
  `The term 'Get-ADUser-Filter' is not recognized` mean the copy lost a space;
  the guide's three-step fallback is easier to retype.

## Checks before blaming the platform

1. Did **Sync Pod Evidence** run after the student saved their files?
2. Is the student working on `PODXX-SRV`? Nobody signs in to a DC.
3. Does the account carry the pod prefix? `ex.employee` without `PXX-` is a
   different object and will not be found.

## Useful one-liners

```powershell
Get-ADUser -Filter * -SearchBase "OU=Pod04,OU=Students,DC=acs-p01,DC=local" |
  Select-Object Name, Enabled
```
