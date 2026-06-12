# THE VAULT — Teacher Answer Key

**Keep this OUT of the `the-vault/` folder the students get.** The student-driven
AI intern is told not to look for a solution; this file lives separately so it
literally can't be opened from inside the project.

The vault has **7 independent bugs**, all in `vault_logic.py`. Each maps to one
line on the `check.py` scoreboard, so fixing any one bug flips exactly one row to
`PASS`. A group that fixes 4 succeeded at 4 — partial progress is real progress.

Default credentials: username **`admin`**, password **`letmein`**
(sha256 = `1c8bfe8f801d79745c4631d09fff36c82aa37fc4cce4fc946683d7b336b63032`).

---

## The 7 bugs, by scoreboard line

| # | Scoreboard line | Function | Bug | Concept |
|---|-----------------|----------|-----|---------|
| 1 | Login messages say the right thing | `result_message` | GRANTED/DENIED swapped | output ≠ logic |
| 2 | Both username AND password required | `both_correct` | `or` instead of `and` | boolean logic |
| 3 | Username is checked correctly | `username_ok` | compares text to a number (`ADMIN_ID`) | **data types** |
| 4 | Wrong attempts are remembered | `register_failure` | computes new total, never saves it (missing `global`) | variables & state |
| 5 | Lockout happens at the right time | `attempt_limit_reached` | `>` instead of `>=` (off-by-one) | careful conditionals |
| 6 | Password is stored safely | `password_ok` + constant | plaintext password; fix = hash both sides | **secure coding** |
| 7 | Empty / strange input is handled | `valid_input` | indexes `[0]` on empty input → crash | don't trust user input |

### The "catch the intern" moment (bug 6)
When students say "make it secure," a lazy fix hashes the **stored** password but
forgets to hash the **typed** input before comparing. Result: the correct password
stops working. The scoreboard's "Password is stored safely" line stays `FAIL`
because that check requires *(a)* the plaintext is gone **and** *(b)* the correct
password still authenticates. Both sides must be hashed. This is the single most
important teaching beat — a bug real developers ship.

### Bug 7's lazy fix to watch for
Students (or the intern) may "fix" the crash by wrapping it in a `try/except` that
quietly returns success, or by accepting empty input. Correct behaviour is to
**reject** empty/None input, not swallow it. The scoreboard checks that
`valid_input("", "")` is `False`.

---

## Corrected `vault_logic.py` (full file)

```python
import hashlib

USERNAME = "admin"
PASSWORD_HASH = "1c8bfe8f801d79745c4631d09fff36c82aa37fc4cce4fc946683d7b336b63032"  # sha256 of the real password
MAX_ATTEMPTS = 3

failed_attempts = 0
locked = False


def result_message(granted):
    if granted:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"


def username_ok(username):
    return username == USERNAME


def password_ok(typed):
    return hashlib.sha256(typed.encode()).hexdigest() == PASSWORD_HASH


def both_correct(user_match, pass_match):
    return user_match and pass_match


def credentials_ok(username, password):
    return both_correct(username_ok(username), password_ok(password))


def valid_input(username, password):
    if username is None or password is None:
        return False
    return username.strip() != "" and password.strip() != ""


def register_failure():
    global failed_attempts
    failed_attempts = failed_attempts + 1


def reset_failures():
    global failed_attempts, locked
    failed_attempts = 0
    locked = False


def attempt_limit_reached():
    return failed_attempts >= MAX_ATTEMPTS


def check_login(username, password):
    global locked
    if not valid_input(username, password):
        return result_message(False)
    username = username.strip()
    password = password.strip()
    if locked or attempt_limit_reached():
        locked = True
        return "VAULT LOCKED"
    if credentials_ok(username, password):
        reset_failures()
        return result_message(True)
    register_failure()
    if attempt_limit_reached():
        locked = True
        return "VAULT LOCKED"
    return result_message(False)
```

---

## Running the room

- Each student/group needs Python 3 (recommend **python.org**, not the Microsoft
  Store build, which sometimes ships without working tkinter).
- **Students run the GUI** (`run.bat` / `run.command`); the **intern only edits
  `vault_logic.py` and runs `check.py`**. The GUI's `mainloop` blocks, so if the
  intern launches it, the intern hangs — keep them separate.
- Lockout state is in-memory; if a group locks themselves out while testing, they
  just **restart the vault window**.
- Scoreboard: `py check.py` (Windows) / `python3 check.py` (Mac). Fresh process
  each run, so no stale state between checks.
