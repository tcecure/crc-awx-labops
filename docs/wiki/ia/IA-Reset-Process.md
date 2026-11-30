# IA reset process

```bash
ansible-playbook playbooks/reset-ia-labs.yml -i inventories/prod.ini -e pods=4
ansible-playbook playbooks/seed-cmmc-ia.yml  -i inventories/prod.ini -e pods=4
```

Both playbooks honour `pods` / `pod_id`, so this pair touches Pod04's AD objects
and `IA-Artifacts` only.

## What reset does not put back

Reset restores the IA accounts, their groups, OUs and descriptions, and the
seeded artifact content on the DC side. It does **not** reach the session host:
the backup scheduled task's principal on `PODXX-SRV` and the host's local
password policy stay as the student left them. Put those back by hand, or
re-provision the member server, before handing the pod to a new learner.

## M3-L2 is domain-wide when seeded on the shared DC

`apply-ia-lab.ps1` seeds M3-L2 with
`Set-ADDefaultDomainPasswordPolicy -MinPasswordLength 6 -ComplexityEnabled $false
-LockoutThreshold 0`, which applies to `acs-p01.local` as a whole, not to one
pod. Reseeding a single pod therefore re-weakens the policy for every pod, and
any pod whose student had already "fixed" the domain policy sees it reverted.
Grading is unaffected — the verifier reads the **session host's local policy**
— but schedule an IA reseed like a change to the domain, not to one pod.

The AC and IA seeds share the evidence-sync path, so run **Sync Pod Evidence**
after reseeding and before the next verify; an earlier mirror defect deleted the
AC/IA seed markers (`tcecure/crc-awx-labops#48`, `#50`).
