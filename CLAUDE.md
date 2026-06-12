# CLAUDE.md — The Vault (maintainer notes)

This repo is a **teaching artifact**, not a normal app. It's a deliberately
broken login screen used to teach high-school students to supervise an AI agent
and catch its mistakes (secure-coding framing). Read this before editing anything.

## ⚠️ The one rule that matters

**`the-vault/vault_logic.py` is supposed to be broken. Do NOT fix its bugs.**

It ships to students with **7 intentional bugs** and must score **0 of 7** on the
scoreboard. If you "clean up" or "fix" it, you destroy the exercise. The *fixed*
version lives only in `teacher-only/SOLUTION.md`. When you change one, keep the
other in sync.

Likewise: **never edit `the-vault/vault_ui.py`** — it's the finished window,
declared off-limits to students and their agent. And **never copy
`teacher-only/SOLUTION.md` into `the-vault/`** — students must not be able to open
the answer key.

## Layout

```
16JulyK12/
├── the-vault/            # what students receive
│   ├── vault_logic.py    # the buggy brain — 7 bugs, must stay 0/7
│   ├── vault_ui.py       # finished tkinter window — OFF-LIMITS, no bugs here
│   ├── check.py          # no-spoiler scoreboard (7 rows)
│   ├── run.bat / run.command   # double-click launchers (Win / Mac)
│   ├── README.md         # student mission brief + work-order format
│   ├── GEMINI.md         # the AI intern's personality lock (students use Gemini)
│   ├── HINTS.md          # 3-rung hint ladder per bug
│   └── bonus.md          # stretch tasks
└── teacher-only/
    └── SOLUTION.md       # fixed vault_logic.py + per-bug explanation (kept OUTSIDE the-vault/)
```

## The bug design (why it's structured this way)

Each bug lives in its **own small function** so fixing one flips **exactly one**
scoreboard row — partial success is real success. Credentials: `admin` / `letmein`
(sha256 `1c8bfe8f801d79745c4631d09fff36c82aa37fc4cce4fc946683d7b336b63032`).

| # | Scoreboard line | Function | Bug |
|---|-----------------|----------|-----|
| 1 | Login messages say the right thing | `result_message` | GRANTED/DENIED swapped |
| 2 | Both username AND password required | `both_correct` | `or` instead of `and` |
| 3 | Username is checked correctly | `username_ok` | text compared to a number (`ADMIN_ID`) |
| 4 | Wrong attempts are remembered | `register_failure` | computes total, never saves it (no `global`) |
| 5 | Lockout happens at the right time | `attempt_limit_reached` | `>` instead of `>=` |
| 6 | Password is stored safely | `password_ok` + constant | plaintext password; fix = hash **both** sides |
| 7 | Empty / strange input is handled | `valid_input` | indexes `[0]` on empty input → crash |

**Bug 6 is the climax:** a lazy fix hashes the *stored* password but forgets the
*typed* one, so the real password stops working. `check.py` catches this because
the "stored safely" row requires *both* (a) no plaintext `letmein` anywhere in the
source **and** (b) the correct password still authenticates. Note (a) means even a
**code comment** containing `letmein` fails the row — don't reintroduce it.

## Commands

```bash
# from inside the-vault/
python3 check.py          # scoreboard — delivered file must read 0/7
python3 vault_ui.py       # opens the window (blocks until closed)
```

Students run: `py check.py` / `py vault_ui.py` on Windows, `python3 ...` on Mac.

## Environment gotcha (this Mac)

The Homebrew **Python 3.14 here was built without `_tkinter`** — `import tkinter`
fails on it, so `vault_ui.py` won't run under `/opt/homebrew/bin/python3`. Use
**`/usr/bin/python3`** (has Tk 8.5) or `python3.11` for anything touching the GUI.
`check.py` and `vault_logic.py` are pure stdlib and run on any Python 3.

## When you change a bug or add one

1. Edit `the-vault/vault_logic.py` (the buggy version).
2. Mirror the corrected line in `teacher-only/SOLUTION.md`.
3. Verify: delivered file = 0/7; the SOLUTION code block = 7/7; each single fix
   flips exactly one row (a fresh `python check.py` process per check — module
   state does not leak between separate runs, but does within one process).
4. Update `HINTS.md` (3 rungs) and the table above if the function/line changed.
