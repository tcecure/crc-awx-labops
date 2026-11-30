# AC reset process

`roles/seed_ac_dc/files/reset-ac-labs.ps1` returns one pod's AC objects and
evidence folders to the seeded state: accounts re-created and re-enabled, group
memberships and OUs put back, `Lab4-2`/`Lab4-3` restored to the seeded
placeholder content.

> **`reset-ac-labs.yml` has no per-pod target.** Unlike the other families, its
> `pod_list` is `range(1, pod_count + 1)` and it ignores `pods` and `pod_id`:
> `-e pods=4` resets **every** pod, destroying other students' AC work. Until
> the playbook takes a pod list, reset a single pod by running the script
> directly on the DC it is seeded from:
>
> ```powershell
> powershell.exe -ExecutionPolicy Bypass `
>   -File C:\Windows\Temp\reset-ac-labs.ps1 -PodId 4
> ```
>
> then clear `C:\CyberLab\Pod04\.families\AC.seeded` and reseed that pod.

Reseeding one pod is safe:

```bash
ansible-playbook playbooks/seed-cmmc-ac.yml -i inventories/prod.ini -e pods=4
```

Never run the reset playbook while a cohort is working: it erases completed lab
state, and the tracker then reads those labs as incomplete.

Before resetting a pod a learner has used, confirm the cohort is finished and
the transcript has been issued — the pod is the only copy of their evidence
until the portal holds an exported artifact.
