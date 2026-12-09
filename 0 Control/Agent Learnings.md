---
type: control
---
# Agent Learnings

One dated line per lesson that would have saved an earlier run time. Newest at the bottom. The lines below came from the original Banyan vault and apply to most setups.

- 2026-11-06: If the vault sits in Google Drive, iCloud or Dropbox, some files are cloud-only placeholders and fail with "Resource deadlock avoided". Skip and report them; never retry in a loop.
- 2026-11-06: Keep the `.git` folder outside a cloud-synced vault (`git --git-dir=<elsewhere> --work-tree=.`). Sync tools and git fight over the index.
- 2026-11-06: Granola's transcript tool needs a paid plan. Summaries are enough for triage; transcripts are for when the owner asks.
- 2026-11-13: Separate scheduled tasks fire all at once when the computer wakes, and race for git. One `daily-chain` task that runs the jobs in order fixed it.
- 2026-12-02: Take every `job-runs.md` timestamp from the system clock (`date`), never from the model's sense of time; estimated times drifted by up to 15 minutes.
- 2026-12-08: Triage got much better once it read the people, org and project notes before the meeting. Typos in names and vague nouns ("the document") resolve against aliases and hub notes.
