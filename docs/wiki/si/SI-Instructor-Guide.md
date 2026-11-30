# SI instructor guide

## What students struggle with

- **File naming.** `SI-M1-L1-Completed.txt` (hyphen) is the single most common
  SI failure. The separator before `Completed` is an underscore.
- **Notepad's `.txt` suffix.** Saving as `SI-M1-L3_Completed.csv` with the
  default "Text Documents" type produces `...csv.txt`. Save as **All Files**.
- **Too short.** A two-line answer fails M1-L1 and M4-L3 (100-byte floor). Point
  the student at the brief's question list rather than at the byte count.
- **M2-L3's second file.** The remediation ticket is a separate record; the
  analysis alone does not pass.
- **Saving to the wrong folder.** Everything belongs in
  `C:\CyberLab\PodXX\SI-Artifacts\`, not on the Desktop.

## Triage

1. `Get-ChildItem C:\CyberLab\Pod04\SI-Artifacts\ | Select-Object Name, Length`
   — names and sizes answer most tickets instantly.
2. Missing `_LAB_READY_*` marker → reseed; the lab was never staged.
3. Files present and long enough but still failing → **Sync Pod Evidence**, then
   re-run the SI verify job.

Confirm the student is reading the seeded report rather than inventing data: SI
answers are checked against the seeded artifacts during instructor review.
