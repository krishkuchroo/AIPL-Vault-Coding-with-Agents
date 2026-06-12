# BONUS — for vault-crackers who finished early

Fixed all 7? The scoreboard says `THE VAULT IS SECURE`? Nice. Here are stretch
challenges. Same rules: **you** decide what to change and why, the intern types.
All of these live in `vault_logic.py` (and you still never touch `vault_ui.py`).

Run `python check.py` after each — note these won't have scoreboard lines, so
you'll test them by **using the vault window** and reasoning about it yourself.
(Welcome to real coding: no scoreboard for the new stuff.)

### 1. Add a second user
Right now there's one account (`admin`). Add a second one, e.g. `guest` with a
different password. *Hint to think about:* one username and one password isn't
enough anymore — how could you store **pairs**? (Look up a Python **dictionary**.)

### 2. Lock for 30 seconds, then reopen
Instead of locking forever, make the vault unlock again 30 seconds after a
lockout. *Think about:* you'll need to remember **when** the lockout happened.
Python's `time` module has `time.time()`.

### 3. Password-strength check
Before accepting a password (in a sign-up version), reject weak ones: too short,
no numbers, etc. *Think about:* `len(password)`, and looping over characters.

### 4. Make the window shake on ACCESS DENIED
This one peeks at the UI, so do it carefully and ask your intern for help with
tkinter — *but you still describe the behaviour you want.* On a denied login,
nudge the window left/right a few times. *Think about:* `root.geometry()` and
`root.after(...)`.

### 5. Count-down warning
Show the user how many tries they have left ("2 attempts remaining") and turn the
message orange on the last try before lockout.

### 6. Hardest: don't store the hash in the file either
Right now the password **hash** still lives in the code. Real systems keep it in
a separate file. Move `PASSWORD_HASH` out to its own small file that the program
reads. *Think about:* opening and reading a file with `open(...)`.

---

**The real bonus skill:** for every one of these, you had to tell the intern
*exactly* what to build and check that it actually did it. That's the job.
