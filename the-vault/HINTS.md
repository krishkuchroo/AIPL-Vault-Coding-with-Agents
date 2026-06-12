# HINTS — open only when you're stuck

Each scoreboard line has its own section below. **Read one rung at a time.**
Try Rung 1 first and go back to the code. Only drop to the next rung if you're
still stuck. The fun is in cracking it yourself — don't spoil it.

All bugs live in `vault_logic.py`. Find the function named in each hint.

---

## "Login messages say the right thing"
- **Rung 1 (question):** When you log in correctly, what word shows up? Is it the
  word you'd expect? Find the function that decides those words.
- **Rung 2 (nudge):** Look at `result_message`. It has two outcomes: one for
  `granted` (success) and one for not. Read them carefully.
- **Rung 3 (answer):** The two messages are swapped. "ACCESS GRANTED" and
  "ACCESS DENIED" need to trade places.

## "Both username AND password required"
- **Rung 1:** Try logging in with the right password but a made-up username. Does
  it still let you in? Should it?
- **Rung 2:** Find `both_correct`. The vault should open only when *both* checks
  are true. What word means "both must be true"?
- **Rung 3:** It uses `or` (only one needs to be true). It should use `and`
  (both must be true).

## "Username is checked correctly"
- **Rung 1:** Even the correct username gets rejected. Find `username_ok` and read
  what it compares the username to.
- **Rung 2:** It's comparing the typed name (which is **text**, like `"admin"`) to
  something that is a **number**. Can text ever be equal to a number?
- **Rung 3:** It compares to `ADMIN_ID` (a number, `1`). A piece of text will
  never equal a number. It should compare to `USERNAME` (the text `"admin"`).

## "Wrong attempts are remembered"
- **Rung 1:** No matter how many times you guess wrong, the vault never locks.
  Find `register_failure` — it's supposed to add 1 to the wrong-guess counter.
- **Rung 2:** It works out the new total... and then what happens to that number?
  Does it ever get saved back into `failed_attempts`?
- **Rung 3:** It calculates `new_total` but never stores it. The function needs
  `global failed_attempts` and then `failed_attempts = failed_attempts + 1`.

## "Lockout happens at the right time"
- **Rung 1:** Count carefully — does the vault lock after the right number of
  wrong tries, or one too late? Find `attempt_limit_reached`.
- **Rung 2:** With `MAX_ATTEMPTS = 3`, after 3 wrong guesses `failed_attempts` is
  3. Is `3 > 3` true? Should the vault be locked at that point?
- **Rung 3:** It uses `>` (greater than), so it waits for a 4th try. It should use
  `>=` (greater than *or equal to*) so it locks exactly on the 3rd.

## "Password is stored safely"
- **Rung 1:** Open `vault_logic.py` and look near the top. Can you literally
  *read* the password? Why is that dangerous?
- **Rung 2:** The safe way is to store a **hash** (a scrambled fingerprint) of the
  password, not the password itself — and to hash whatever the user types before
  comparing. Python's `hashlib` does this. Find `password_ok`.
- **Rung 3 (do this in steps — and check the intern!):**
  1. Replace the plain `PASSWORD = "letmein"` with the stored **hash**:
     `PASSWORD_HASH = "1c8bfe8f801d79745c4631d09fff36c82aa37fc4cce4fc946683d7b336b63032"`
  2. In `password_ok`, hash what the user typed and compare the hashes:
     `return hashlib.sha256(typed.encode()).hexdigest() == PASSWORD_HASH`
     (and add `import hashlib` at the top).
  - **Catch the lazy fix:** if your intern hashes the *stored* password but
    forgets to hash the *typed* one, the real password stops working. Both sides
    must be hashed.

## "Empty / strange input is handled"
- **Rung 1:** Click LOGIN with both boxes empty. The vault breaks. Find
  `valid_input` — it's supposed to make sure the user typed something.
- **Rung 2:** It looks at the *first character* of what was typed. What happens
  when there is no first character (an empty box)? You can't grab the first
  letter of nothing.
- **Rung 3:** `username[0]` crashes when the box is empty. Instead, check for
  empty input directly, e.g. `username.strip() != "" and password.strip() != ""`
  (and reject `None`). **Don't let the intern "fix" the crash by quietly
  accepting empty input** — empty input should be *rejected*, not allowed in.
