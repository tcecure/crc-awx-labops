# DigitalRCC portal

The portal (<https://my.digitalrcc.com>, repo `tcecure/drcc-lab-companion`) is the
student and staff front end. The authoritative documentation for each feature
lives beside the code in that repository; this page says what exists and where to
read more.

| Feature | Route | What it does | Reference |
| --- | --- | --- | --- |
| Start Here / lab credentials | `/student` | Stores each seat's pod password encrypted, shows a student only their own, hands rotations to AWX | `docs/lab-credentials.md` |
| Training progress | `/student/training` | Read-only per-pod lab progress from the tracker's authenticated endpoint | `docs/student-training-progress.md` |
| Documents | `/student/documents` | The learner's own transcripts, certificates and evidence exports | `docs/cohort-file-repository.md` |
| Support tickets | `/student/support` | Portal-first support; email only notifies | `docs/support-ticket-workflow.md` |
| Cohort files | `/admin/files` | Per-cohort repository: `transcripts`, `certificates`, `evidence` (filed to one learner) and `guides`, `reports` (never attached to a student); 60-second signed downloads, 50 MiB cap | `docs/cohort-file-repository.md` |
| Student progress | `/admin/progress` | Per-cohort standings, frozen snapshots once a cohort finishes | `docs/cohort-progress.md` |
| Live Operations | `/admin/live-operations` | Staff view over real Moodle activity | `docs/live-operations.md` |
| Community Impact | `/admin/community-impact` | Donor-facing, aggregate and PII-free | `docs/community-impact.md` |
| Lab health | `/admin` | Read-only Proxmox health for non-technical staff | `docs/lab-health-monitoring.md` |

## Onboarding path

Enrollment queues the learner; the assignment runner allocates seat, pod and lab
username at 01:00 Eastern on the cohort start date, then the portal sends the
invite and seat emails and pushes the rotated password to AD and Guacamole.
Cohort assignments are unique per `(user_id, cohort_number)` and seats unique per
`(cohort_number, seat_number)`; a pod frees up when the earlier assignment is
marked **completed**, not when its date window ends.

## Guides

The six downloadable guide PDFs under `public/guides/` are generated from the
Markdown sources in this repository (`docs/*-Lab-Completion-Guide.md`), so a
guide change lands here first and is republished to the portal afterwards.
Command blocks in those sources must stay within the PDF code column —
`scripts/check_guide_code_wraps.py` enforces it, because a line that wraps at a
hyphen makes a student paste `PXXSANITIZED` instead of `PXX-SANITIZED`.
