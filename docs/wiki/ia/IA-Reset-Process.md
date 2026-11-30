# IA reset process

```bash
ansible-playbook playbooks/reset-ia-labs.yml -i inventories/prod.ini -e pods=4
ansible-playbook playbooks/seed-cmmc-ia.yml  -i inventories/prod.ini -e pods=4
```

Reset re-creates and re-enables the IA accounts, restores their groups, OUs and
descriptions, puts the backup scheduled task back on the human account, reverts
the host password policy and restores `IA-Artifacts` to the seeded content.

Per pod only. Note that the AC and IA seeds share the evidence-sync path, so run
the sync after reseeding and before the next verify; an earlier defect in the
mirror deleted the AC/IA seed markers (`tcecure/crc-awx-labops#48`, `#50`).
