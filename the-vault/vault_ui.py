"""
vault_ui.py  --  THE VAULT WINDOW

================================  DO NOT EDIT  ================================
This file is OFF-LIMITS. It already works. It draws the window, the boxes,
and the buttons, and it shows the colours. It does NOT contain any of the
bugs. All the bugs live in vault_logic.py -- that is the only file to edit.

If your intern offers to "fix" or "look at" this file, say no.
==============================================================================
"""

import tkinter as tk

import vault_logic


# --- colours -----------------------------------------------------------------
BG = "#0f1226"
PANEL = "#1b1f3b"
TEXT = "#e6e8ff"
ACCENT = "#7c8cff"
GREEN = "#1faa59"
RED = "#c0392b"
GREY = "#3a3f63"


class VaultApp:
    def __init__(self, root):
        self.root = root
        root.title("THE VAULT")
        root.configure(bg=BG)
        root.geometry("420x440")
        root.resizable(False, False)

        tk.Label(root, text="THE VAULT", bg=BG, fg=ACCENT,
                 font=("Helvetica", 26, "bold")).pack(pady=(28, 4))
        tk.Label(root, text="Authorised personnel only", bg=BG, fg=TEXT,
                 font=("Helvetica", 11)).pack(pady=(0, 18))

        panel = tk.Frame(root, bg=PANEL, padx=24, pady=22)
        panel.pack(padx=24, fill="x")

        tk.Label(panel, text="Username", bg=PANEL, fg=TEXT,
                 font=("Helvetica", 11, "bold"), anchor="w").pack(fill="x")
        self.user_entry = tk.Entry(panel, font=("Helvetica", 13),
                                   bg="#ffffff", fg="#111111",
                                   relief="flat", insertbackground="#111111")
        self.user_entry.pack(fill="x", pady=(4, 14), ipady=5)

        tk.Label(panel, text="Password", bg=PANEL, fg=TEXT,
                 font=("Helvetica", 11, "bold"), anchor="w").pack(fill="x")
        self.pass_entry = tk.Entry(panel, font=("Helvetica", 13), show="*",
                                   bg="#ffffff", fg="#111111",
                                   relief="flat", insertbackground="#111111")
        self.pass_entry.pack(fill="x", pady=(4, 18), ipady=5)
        self.pass_entry.bind("<Return>", lambda _e: self.attempt_login())

        self.login_btn = tk.Button(panel, text="LOGIN", command=self.attempt_login,
                                   bg=ACCENT, fg="#0f1226", activebackground="#5b6bff",
                                   font=("Helvetica", 13, "bold"), relief="flat",
                                   cursor="hand2")
        self.login_btn.pack(fill="x", ipady=6)

        # status banner
        self.banner = tk.Label(root, text="ENTER CREDENTIALS", bg=GREY, fg=TEXT,
                               font=("Helvetica", 15, "bold"))
        self.banner.pack(fill="x", padx=24, pady=(20, 6), ipady=12)

        self.attempts_label = tk.Label(root, text="", bg=BG, fg=TEXT,
                                       font=("Helvetica", 10))
        self.attempts_label.pack()

        self.user_entry.focus()

    def attempt_login(self):
        username = self.user_entry.get()
        password = self.pass_entry.get()

        # All the thinking happens in vault_logic. The window just shows the result.
        status = vault_logic.check_login(username, password)
        self.show(status)

    def show(self, status):
        if status == "ACCESS GRANTED":
            colour = GREEN
        elif status == "VAULT LOCKED":
            colour = RED
        else:
            colour = RED
        self.banner.configure(text=status, bg=colour)

        used = vault_logic.failed_attempts
        total = vault_logic.MAX_ATTEMPTS
        if vault_logic.locked:
            self.attempts_label.configure(text="The vault is locked. Restart the app to reset.")
        else:
            self.attempts_label.configure(text="Wrong attempts: %s of %s" % (used, total))


def main():
    root = tk.Tk()
    VaultApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
