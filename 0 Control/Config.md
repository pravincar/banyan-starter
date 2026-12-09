---
type: control
cssclasses:
  - wide
owner: Sam Mehta
timezone: Asia/Kolkata
chain_times:
  - "07:30"
  - "19:30"
planted: 2026-11-30
private_folders:
  - 7 Personal/Health
  - 7 Personal/Finance
  - 7 Personal/Private
---
# Config

Your settings, in one place. Every job spec, script and view reads them from here, so you can pull later updates to `0 Control/jobs/` without merge conflicts.

| Setting | What it does |
|---|---|
| `owner` | Your name. Jobs use it to tell your actions from other people's ("Sam will send…" is yours). |
| `timezone` | An IANA name such as `Asia/Kolkata`, `Europe/London` or `America/New_York`. Day boundaries, job-run timestamps and the brief use it. |
| `chain_times` | When the `daily-chain` scheduled task runs. Set the same times on the task itself. Home warns you when a slot was missed. |
| `planted` | The day you started. The Banyan tree on Home counts its age from here. |
| `private_folders` | Folders no job may read and git never tracks. Keep this list and `.gitignore` in step. |

The example data in this vault belongs to a made-up consultant, Sam Mehta. Change `owner` to your own name when you delete the examples (see the README).
