# Architecture

```
Moodle -> rpa -> data/raw_assignments.json -> processing -> data/assignments.json -> bot -> Discord
```

Each stage only depends on the file before it, so the three parts can be built separately.
`samples/raw_assignments.json` stands in for real Moodle data until scraping works.

| Part | Code | Status |
|---|---|---|
| RPA | `src/student_autopilot/rpa/` | Standard login drafted, scraping to do |
| Data processing | `src/student_autopilot/processing/` | Basic version works |
| Discord bot | `src/student_autopilot/bot/` | `/deadlines` drafted, reminders to do |

## Raw record format

The RPA part must produce a JSON list of records like this. Agree as a team before changing it.

| Field | Type | Meaning |
|---|---|---|
| `id` | number or string | Moodle's id, used to remove duplicates |
| `title` | string | Assignment name |
| `course` | string | Course name |
| `due` | number or null | Due date as a Unix timestamp in seconds |
| `url` | string | Link to the assignment |

## Scope

The tool only reads from Moodle. It does not submit work or answer quizzes.
Credentials stay in `.env` and scraped data stays in `data/`; git ignores both.
