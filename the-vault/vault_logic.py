"""
vault_logic.py  --  THE BRAIN OF THE VAULT

This is the ONLY file you and your AI intern are allowed to edit.
Do NOT touch vault_ui.py (the window) -- it already works.

The vault is broken. Somewhere in here are bugs. Your job: figure out what
each one is, tell your intern exactly what to change and WHY, then re-run
`python check.py` to see if you fixed it.

Every function below does one small job. Read them carefully.
"""

# ---------------------------------------------------------------------------
# Settings (the "facts" the vault knows)
# ---------------------------------------------------------------------------

USERNAME = "admin"
PASSWORD = "letmein"          # the real password
ADMIN_ID = 1                  # the admin account's id number
MAX_ATTEMPTS = 3              # how many wrong tries before the vault locks

# ---------------------------------------------------------------------------
# State (things that change while the program runs)
# ---------------------------------------------------------------------------

failed_attempts = 0           # how many times someone has guessed wrong
locked = False                # is the vault locked right now?


# ---------------------------------------------------------------------------
# The small jobs
# ---------------------------------------------------------------------------

def result_message(granted):
    """Turn a yes/no answer into the words shown on the screen."""
    if granted:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"


def username_ok(username):
    """Is this the right username?"""
    return username == ADMIN_ID


def password_ok(typed):
    """Is this the right password?"""
    return typed == PASSWORD


def both_correct(user_match, pass_match):
    """The vault should open only when BOTH the username AND password match."""
    return user_match or pass_match


def credentials_ok(username, password):
    """Check the username and the password together."""
    return both_correct(username_ok(username), password_ok(password))


def valid_input(username, password):
    """Make sure the user actually typed something sensible."""
    return username[0] != " " and password[0] != " "


def register_failure():
    """Remember that someone just guessed wrong."""
    new_total = failed_attempts + 1     # worked out the new total...
    # ...but it never gets saved back into failed_attempts


def reset_failures():
    """Wipe the slate clean after a correct login."""
    global failed_attempts, locked
    failed_attempts = 0
    locked = False


def attempt_limit_reached():
    """Has the user run out of tries?"""
    return failed_attempts > MAX_ATTEMPTS


# ---------------------------------------------------------------------------
# The boss function -- this is the one the window calls when LOGIN is clicked
# ---------------------------------------------------------------------------

def check_login(username, password):
    """Decide what happens when someone tries to log in.

    Returns one of: "ACCESS GRANTED", "ACCESS DENIED", "VAULT LOCKED".
    """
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
