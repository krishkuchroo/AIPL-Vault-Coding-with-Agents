"""
check.py  --  THE VAULT SCOREBOARD

Run this any time to see how the vault is doing:

    Windows:   py check.py        (or:  python check.py)
    Mac:       python3 check.py

It tells you which behaviours PASS and which FAIL. It will NOT tell you why
or how to fix anything -- that is your job. Each line is a separate behaviour,
so you can fix the vault one piece at a time and watch a line turn to PASS.
"""

import hashlib
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import vault_logic


# sha256("letmein") -- used only to recognise a correctly-hashed password.
EXPECTED_HASH = "1c8bfe8f801d79745c4631d09fff36c82aa37fc4cce4fc946683d7b336b63032"


def fresh():
    """Reload the logic so each test starts from a clean slate."""
    return importlib.reload(vault_logic)


def safe(fn):
    """Run a test. If the code crashes, that counts as a FAIL (not a stop)."""
    try:
        return bool(fn())
    except Exception:
        return False


# --- the seven behaviours ----------------------------------------------------

def check_messages():
    v = fresh()
    return (v.result_message(True) == "ACCESS GRANTED"
            and v.result_message(False) == "ACCESS DENIED")


def check_both_fields():
    v = fresh()
    # The vault should open only when BOTH checks pass -- not just one.
    return (v.both_correct(True, True) is True
            and v.both_correct(True, False) is False
            and v.both_correct(False, True) is False)


def check_username():
    v = fresh()
    return v.username_ok("admin") is True and v.username_ok("intruder") is False


def check_attempts_remembered():
    v = fresh()
    v.reset_failures()
    v.register_failure()
    v.register_failure()
    return v.failed_attempts == 2


def check_lockout_timing():
    v = fresh()
    v.failed_attempts = v.MAX_ATTEMPTS
    locks_on_time = v.attempt_limit_reached() is True
    v.failed_attempts = v.MAX_ATTEMPTS - 1
    not_too_early = v.attempt_limit_reached() is False
    return locks_on_time and not_too_early


def check_password_stored_safely():
    v = fresh()
    # 1) the real password must NOT be sitting in the file as plain text
    with open(os.path.join(HERE, "vault_logic.py"), "r", encoding="utf-8") as f:
        source = f.read()
    plaintext_gone = "letmein" not in source
    # 2) the correct password must still work, and a wrong one must not
    accepts_real = v.password_ok("letmein") is True
    rejects_fake = v.password_ok("guess") is False
    return plaintext_gone and accepts_real and rejects_fake


def check_bad_input_handled():
    v = fresh()
    good = v.valid_input("admin", "letmein") is True
    empty_rejected = v.valid_input("", "") is False
    return good and empty_rejected


TESTS = [
    ("Login messages say the right thing", check_messages),
    ("Both username AND password required", check_both_fields),
    ("Username is checked correctly", check_username),
    ("Wrong attempts are remembered", check_attempts_remembered),
    ("Lockout happens at the right time", check_lockout_timing),
    ("Password is stored safely", check_password_stored_safely),
    ("Empty / strange input is handled", check_bad_input_handled),
]


def main():
    print()
    print("=" * 44)
    print("           THE VAULT  --  SCOREBOARD")
    print("=" * 44)
    passed = 0
    for label, fn in TESTS:
        ok = safe(fn)
        mark = "PASS" if ok else "FAIL"
        print("  [%s]  %s" % (mark, label))
        if ok:
            passed += 1
    print("-" * 44)
    print("  %s of %s behaviours working" % (passed, len(TESTS)))
    print("=" * 44)
    if passed == len(TESTS):
        print("  THE VAULT IS SECURE. Nice work.")
    else:
        print("  Keep going -- pick one FAIL and investigate it.")
    print()


if __name__ == "__main__":
    main()
