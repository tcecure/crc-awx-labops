# SI reset process

SI artifacts live on the pod session host, but both playbooks default to
`crc_target_mode=shared_dc` and will otherwise run against the DC, leaving the
student's desktop untouched. Pass the mode explicitly:

```bash
ansible-playbook playbooks/reset-si-labs.yml -i inventories/prod.ini \
  -e crc_target_mode=member_server -e pod_id=4
ansible-playbook playbooks/seed-cmmc-si.yml -i inventories/prod.ini \
  -e crc_target_mode=member_server -e pods=4
```

In member-server mode the pod is derived from the host name (`POD04-SRV` → pod
4), so limit the run with `--limit POD04-SRV` or `-e pod_id=4`; a bare run hits
every pod server.

Reset clears `C:\CyberLab\PodXX\SI-Artifacts\`, including every
`*_Completed.txt` the student wrote, and reseeds the briefs, sample reports,
logs and `_LAB_READY_*` markers. There is no partial reset — a single lab cannot
be reset on its own. It leaves AC and IA artifacts alone, and does not remove
`PXX-d.chen`, which IA shares.

Because the student's analysis exists nowhere else, export the artifact folder
before resetting a pod whose learner may still need their evidence.
