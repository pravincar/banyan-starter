---
type: job
job: git-sync
runner: step 1 of `daily-chain`
schedule: via daily-chain
version: 1
---
# Job: git sync

Step 1 of [[daily-chain]]. Commits leftover job output, pulls from the remote, checks nothing private is about to leave the machine, and pushes. The only job that pushes.

Skip this job (log `skipped: no remote`) if the vault has no git remote. Banyan works fine as a local-only repo.

## Hard rules
- Never `git add -A`, stash, reset, rebase or checkout a file the owner has edited. Stage only the paths named below.
- Never push a commit that touches a folder listed under `private_folders` in Config.

## Steps
1. **Lock.** If `.git/index.lock` exists and is older than 10 minutes, log FAILED ("stale git lock") and stop. If it is newer, something else is using git: log `skipped` and stop.
2. **Leftover job output.** If an earlier job skipped its commit, stage only these when modified or untracked: `0 Control/reports/job-runs.md`, `0 Control/reports/token-usage.md`, `0 Control/connectors/*/state.json`, and untracked files in `5 Knowledge/Meetings/` and `5 Knowledge/Transcripts/`. If anything was staged, commit `chore: sweep job output`.
3. **Fetch.** `git fetch origin`, then read `git status -sb` for ahead/behind.
4. **Behind only.** `git merge --ff-only origin/main`. If it fails because a file with the owner's uncommitted edits would be overwritten, log FAILED with the file names and stop.
5. **Diverged** (ahead and behind). Merge only when it is provably safe: `git merge-tree --write-tree HEAD origin/main` exits 0, the incoming change has no deletes or renames, and none of the incoming paths has uncommitted local edits. Then merge normally. If any check fails, do not merge: log FAILED "diverged: N ahead, M behind; needs a manual merge" and stop.
6. **Privacy check.** `git log origin/main..HEAD --name-only --format=`. If any path is inside a `private_folders` entry, do not push: log FAILED and stop.
7. **Push.** If ahead, `git push origin main` once, with a 10-minute timeout. Do not retry on failure.
8. **Log.** Append `| <YYYY-MM-DD HH:MM> | git-sync | ok | pushed <n>, pulled <m> | <notes> |` to `0 Control/reports/job-runs.md`, commit it as `jobs: git-sync log` and push once more.

## Failure
Append `| <YYYY-MM-DD HH:MM> | git-sync | FAILED | - | <exact error> |` to `job-runs.md` (don't commit it) and stop.

## Changelog
- v1: first version in the starter. The original also handled a gitdir outside a Google Drive vault and Git LFS; add those back if you need them (see `0 Control/Design notes.md`).
