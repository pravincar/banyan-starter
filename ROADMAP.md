# Roadmap

What is planned, roughly in order. Want one of these sooner, or something else? Open a **Job request** issue. Built one? See [CONTRIBUTING.md](CONTRIBUTING.md).

## Next

### Calendars → today's schedule
- **`calendar-pull` job** (new daily-chain step, before the brief). Reads every calendar you connect (work Google, personal Google, Outlook, a client's shared calendar) through your agent's connectors, merges them, and drops duplicates of the same event.
- **Writes `## Schedule`** in today's daily note: time, title, project (matched by hub aliases), attendees (linked to person notes), and a prep link to the last meeting with the same people.
- **Home panel** "Today's schedule" replaces the placeholder that is there now.
- **Feeds the timesheet** with real meeting durations, and flags out-of-office days.
- Open question: whether to write calendar events as notes or only into the daily note. Leaning towards the daily note only, to keep the vault small.

### Pre-meeting brief
- Thirty minutes before a meeting, a short card in the daily note: who's coming, their `ask_about` list, open tasks with them, what was promised last time.

## Later
- **Task research**: pre-research open tasks overnight (what the vault, your files and the web already hold) and list what only you can supply. Exists in the original vault; needs generalising.
- **Thread links**: link each task to the AI chats that worked on it.
- **Usage budget**: show AI plan usage on Home and hold background research when you're close to a limit.
- **Email triage**: find actionable emails and propose tasks, with the same review pile.
- **Weekly review**: propose People/Org notes for anyone you met twice, and atomic notes from the week.

## Done
- Context-aware meeting triage (people, org and project notes loaded before extraction).
- Drop folder for any transcript tool.
- AI work log → weekly timesheet.
- Self-improving loop (`job-refine` + Approve/Dismiss on Home).
