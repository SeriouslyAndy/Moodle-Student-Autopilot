# Moodle Student Autopilot

Gets the assignment deadlines from Moodle n shows them in Discord, so nobody has 2 check Moodle every day

Project for Systems Engineering

It only reads from Moodle. Doesnt submit work or answer quizzes

## How it works

```
Moodle -> rpa -> raw json -> processing -> clean json -> bot -> Discord
```

Each part only needs the file from the part before it, so we can work on all 3 at the same time

## Status

| Part | Job | Status |
| :--- | :--- | :--- |
| RPA | Logs in 2 Moodle, collects the assignments | Login drafted (not tested on real Moodle yet), scraping not done |
| Data processing | Cleans, removes duplicates, sorts by due date | Basic version works |
| Discord bot | `/deadlines` command | Drafted (not tested on Discord yet), reminders not done |

## Struct

```
Moodle-Student-Autopilot/
├── src/student_autopilot/
│   ├── __main__.py          the commands: scrape, process, bot
│   ├── config.py            settings from .env
│   ├── models.py            what an assignment looks like
│   ├── storage.py           reads n writes the json files
│   ├── rpa/
│   │   └── moodle.py        login, scraping
│   ├── processing/
│   │   └── clean.py         clean, sort, filter
│   └── bot/
│       └── client.py        discord bot
├── samples/                 fake data, 2 work without Moodle
├── tests/
├── docs/
│   └── architecture.md      data format between the parts
├── .env.example             copy this 2 .env
└── pyproject.toml           dependencies
```

## Setup

Needs Python 3.11 or newer. Commands r for PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
playwright install chromium
Copy-Item .env.example .env
```

Then fill in `.env`:

| Setting | What goes in it |
| :--- | :--- |
| `MOODLE_URL` | Address of the Moodle site |
| `MOODLE_USERNAME`, `MOODLE_PASSWORD` | Ur Moodle login |
| `HEADLESS` | `false` if u want 2 see the browser while it works |
| `DISCORD_TOKEN` | Token of the Discord bot |

**Never commit `.env`**, it has ur password in it (git already ignores it, same for `data/`)

## How 2 run

| Command | What it does |
| :--- | :--- |
| `python -m student_autopilot scrape` | Gets the data from Moodle (not done yet) |
| `python -m student_autopilot process` | Cleans the data |
| `python -m student_autopilot bot` | Starts the Discord bot |
| `pytest` | Runs the tests |

No scraping yet, so use the fake data 4 now:

```powershell
python -m student_autopilot process --raw samples/raw_assignments.json
```

## Git rules

- Dont push straight 2 `main`, make a branch: `feature/rpa-...`, `feature/processing-...`, `feature/bot-...` or `docs/...`
- Small commits w a clear message, like `Add Moodle calendar scraping`
- Open a pull request n let some1 else check it before merge

## Things 2 do

- RPA: scraping from the Moodle calendar
- Login: check if our Moodle uses its own login or the university one, cuz that needs a different login step
- Discord bot: automatic reminders
- Docs: write down the process
- Presentation
