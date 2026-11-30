# AC reset process

`playbooks/reset-ac-labs.yml` returns one pod's AC objects and evidence folders
to the seeded state: accounts re-created and re-enabled, group memberships and
OUs put back, `Lab4-2`/`Lab4-3` restored to the seeded placeholder content.

```bash
ansible-playbook playbooks/reset-ac-labs.yml -i inventories/prod.ini -e pods=4
ansible-playbook playbooks/seed-cmmc-ac.yml  -i inventories/prod.ini -e pods=4
```

Reset is **per pod**. Never run it across the estate while a cohort is working:
it erases completed lab state, and the tracker will then read those labs as
incomplete.

Before resetting a pod that a learner has used, confirm the cohort is finished
and the learner's transcript has been issued — the pod is the only copy of their
evidence until the portal holds an exported artifact.
