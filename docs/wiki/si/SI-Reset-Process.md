# SI reset process

```bash
ansible-playbook playbooks/reset-si-labs.yml -i inventories/prod.ini -e pods=4
ansible-playbook playbooks/seed-cmmc-si.yml  -i inventories/prod.ini -e pods=4
```

Reset clears `C:\CyberLab\PodXX\SI-Artifacts\`, including every
`*_Completed.txt` the student wrote, and reseeds the briefs, sample reports,
logs and `_LAB_READY_*` markers. There is no partial reset — a single lab cannot
be reset on its own.

Because the student's analysis exists nowhere else, export the artifact folder
before resetting a pod whose learner may still need their evidence.
