# CyDeploy (staged, not deployed)

CyDeploy is **not installed on any pod**. As of the last check of all twenty pod
servers there is no `CyDefenseService` or `CyDefenseImagingHelper`, no installed
product, no `C:\CyberLab\_Tools\CyDeploy` directory and no CYDEPLOY job template
in AWX.

What exists is staged and feature-flagged off:

- `tcecure/crc-awx-labops#51` — playbooks, roles, four labs (SI-M5-L1/L2/L3,
  SC-M5-L1), docs; installation disabled by default and fail-closed on protected
  pods.
- `ebarlowjr2/tcecure_cyberlab#13` — tracker catalog entries, hidden from
  students.

## Before anything is installed

1. Merge both PRs and stage the vendor MSI on the AWX control node.
2. Create the manually launched job templates (no schedules).
3. Pilot on two **inactive** pods: snapshot → install → seed/verify/reset →
   remove → snapshot restore.
4. Only then widen, and only to pods with no active learner.

Pods holding active cohort seats are out of scope without explicit approval.
