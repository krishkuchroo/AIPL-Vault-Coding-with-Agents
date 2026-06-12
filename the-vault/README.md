# THE VAULT — Your Mission

You've just been put in charge of a high-security vault. There's one problem:
the login system is **broken**. Wrong passwords get in. Right passwords get
rejected. Type nothing and the whole thing crashes. Somebody has to fix it.

That somebody is **you** — but you're not going to type the fixes yourself.
You've got an **AI intern** to do the typing. The catch? Your intern is new,
a little clueless, and will only do *exactly* what you tell it. It won't think
for you. **You're the boss. You catch the mistakes. You decide what's right.**

---

## Setup (one time)

1. Make sure Python 3 is installed. (If you're installing it, get it from
   **python.org** — the Microsoft Store version sometimes hides the window part.)
2. Open this folder.

## How to open the vault

- **Windows:** double-click **`run.bat`**
- **Mac:** double-click **`run.command`** (or in a terminal: `python3 vault_ui.py`)

A window pops up. Try to log in. Play around. Notice everything that's wrong —
that's your bug list. **You don't need the password to find bugs; you need to
notice when the vault does something it shouldn't.**

> ⚠️ **You run the window. Your intern does NOT.** The window stays open until
> you close it, which would freeze your intern. Keep the vault in one window and
> talk to your intern in another.

## How to check your progress

In your intern's terminal (or your own), run:

- **Windows:** `py check.py`
- **Mac:** `python3 check.py`

You'll get a **scoreboard** — a list of behaviours, each marked `PASS` or `FAIL`.
It will **not** tell you what's wrong or how to fix it. That's your job. Every
time you fix something, run it again and watch a line flip to `PASS`.

---

## The rules of working with your intern

Your intern only responds to a proper **work order**. A work order has three parts:

> **1. What's wrong** · **2. What to change** · **3. Why**

❌ Bad (your intern will refuse): *"Fix the login."*
✅ Good: *"When I type the wrong password it still lets me in. The check should
only pass when the username AND the password are both right — change the `or` to
`and`, because we need both to be true."*

**You must be able to explain *why* your fix is right.** If you can't explain it,
you don't understand the bug yet — and you might be telling your intern to do
something dumb. That's the whole game: **catch the bad fix before it ships.**

Other rules:
- **One bug at a time.** "Fix everything" does nothing.
- **The intern never touches `vault_ui.py`** (the window). All bugs live in
  **`vault_logic.py`** — the only file you edit.
- Stuck? Open **`HINTS.md`** for a nudge. Finished early? Open **`bonus.md`**.

---

## The big one

The last and most important fix is about **security**. Right now the real
password is sitting in `vault_logic.py` in plain text — anyone who opens the
file can just *read* it. When you tell your intern to fix that by **hashing** the
password, watch it like a hawk: a lazy fix will hash the *stored* password but
forget to hash the password the user *types* — and then the real password stops
working. **Catch it.**

> **Remember this:**
> *Don't trust what the user types, and never store a password where someone can read it.*
