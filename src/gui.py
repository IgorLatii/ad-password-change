
import tkinter as tk
from tkinter import ttk, messagebox
from threading import Thread
from queue import Queue, Empty

from src.backend import PasswordService, PasswordChangeError
from src.config import APP_NAME, APP_VERSION, ICON_PATH, load_domain


class PasswordChangeApp(tk.Tk):
    """Graphical interface for Active Directory password changes."""

    def __init__(self):
        super().__init__()

        self.title(f"{APP_NAME} v{APP_VERSION}")
        self.geometry("480x540")
        self.resizable(False, False)

        self.busy = False
        self.results = Queue()

        if ICON_PATH.exists():
            self.iconbitmap(str(ICON_PATH))

        self.protocol("WM_DELETE_WINDOW", self._close)

        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self, padding=25)
        frame.pack(fill="both", expand=True)

        self.frame = frame

        ttk.Label(
            frame,
            text="Schimbarea parolei",
            font=("Segoe UI", 20, "bold"),
        ).pack(anchor="w")

        ttk.Label(
            frame,
            text="Active Directory",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(0, 18))

        self.domain = self._create_field("Domeniu")
        self.domain.insert(0, load_domain())

        self.username = self._create_field("Nume de utilizator")

        self.old_password = self._create_field(
            "Parola actuală", password=True
        )

        self.new_password = self._create_field(
            "Parola nouă", password=True
        )

        self.confirm_password = self._create_field(
            "Confirmați parola nouă", password=True
        )

        self.password_fields = (
            self.old_password,
            self.new_password,
            self.confirm_password,
        )

        self.show_passwords = tk.BooleanVar(value=False)

        ttk.Checkbutton(
            frame,
            text="Afișează parolele",
            variable=self.show_passwords,
            command=self._toggle_passwords,
        ).pack(anchor="w")

        self.submit_button = ttk.Button(
            frame,
            text="Schimbă parola",
            command=self._submit,
        )

        self.submit_button.pack(fill="x", pady=(15, 10))

        self.status = tk.StringVar(value="Pregătit.")

        ttk.Label(
            frame,
            textvariable=self.status,
        ).pack(anchor="w")

        self.username.focus()

    def _create_field(self, label, password=False):
        ttk.Label(
            self.frame,
            text=label,
        ).pack(anchor="w")

        entry = ttk.Entry(
            self.frame,
            show="*" if password else "",
            font=("Segoe UI", 11),
        )

        entry.pack(fill="x", pady=(3, 10))

        return entry

    def _toggle_passwords(self):
        mask = "" if self.show_passwords.get() else "*"

        for field in self.password_fields:
            field.configure(show=mask)

    def _clear_passwords(self):
        for field in self.password_fields:
            field.delete(0, tk.END)

    def _submit(self):
        if self.busy:
            return

        domain = self.domain.get().strip()
        username = self.username.get().strip()
        old = self.old_password.get()
        new = self.new_password.get()
        confirmation = self.confirm_password.get()

        if not all((domain, username, old, new, confirmation)):
            messagebox.showwarning(
                "Atenție",
                "Completați toate câmpurile.",
            )
            return

        if "\\" in username or "@" in username:
            messagebox.showwarning(
                "Atenție",
                "Introduceți doar numele de utilizator.",
            )
            return

        if new != confirmation:
            messagebox.showwarning(
                "Atenție",
                "Parolele noi nu coincid.",
            )
            return

        if old == new:
            messagebox.showwarning(
                "Atenție",
                "Parola nouă trebuie să fie diferită.",
            )
            return

        self.busy = True
        self.submit_button.configure(state="disabled")
        self.status.set("Se schimbă parola...")

        self._clear_passwords()

        Thread(
            target=self._execute,
            args=(domain, username, old, new),
            daemon=True,
        ).start()

        self.after(100, self._poll_result)

    def _execute(self, domain, username, old, new):
        try:
            service = PasswordService(domain)
            service.change(username, old, new)
            self.results.put((True, ""))

        except PasswordChangeError as error:
            self.results.put((False, str(error)))

        except Exception:
            self.results.put(
                (False, "Operațiunea nu a putut fi executată.")
            )

    def _poll_result(self):
        try:
            success, message = self.results.get_nowait()

        except Empty:
            self.after(100, self._poll_result)
            return

        self.busy = False
        self.submit_button.configure(state="normal")

        if success:
            self.status.set("Parola a fost schimbată cu succes.")

            messagebox.showinfo(
                "Succes",
                "Parola a fost schimbată cu succes!",
            )

        else:
            self.status.set("Schimbarea parolei a eșuat.")

            messagebox.showerror("Eroare", message)

    def _close(self):
        if self.busy:
            messagebox.showwarning(
                "Atenție",
                "Operațiunea este în curs.",
            )
            return

        self._clear_passwords()
        self.destroy()
