import tkinter as tk
import random
import string


def generate_password(length):
    characters = string.ascii_letters + string.digits + "!@#$%^&*()-+"
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


class PasswordGenerator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Password Generator")
        self.root.geometry("350x250")

        self.length_label = tk.Label(
            self.root,
            text="Password Length:"
        )
        self.length_label.pack(pady=5)

        self.length_entry = tk.Entry(self.root)
        self.length_entry.pack(pady=5)

        self.generate_button = tk.Button(
            self.root,
            text="Generate Passwords",
            command=self.on_generate
        )
        self.generate_button.pack(pady=10)

        self.password1 = tk.Label(
            self.root,
            text="Password 1: "
        )
        self.password1.pack(pady=5)

        self.password2 = tk.Label(
            self.root,
            text="Password 2: "
        )
        self.password2.pack(pady=5)

        self.password3 = tk.Label(
            self.root,
            text="Password 3: "
        )
        self.password3.pack(pady=5)

        self.error_label = tk.Label(
            self.root,
            text="",
            fg="red"
        )
        self.error_label.pack()

    def on_generate(self):
        try:
            length = int(self.length_entry.get())

            if length <= 0:
                self.error_label.config(
                    text="Please enter a number greater than 0."
                )
                return

            self.error_label.config(text="")

            self.password1.config(
                text=f"Password 1: {generate_password(length)}"
            )

            self.password2.config(
                text=f"Password 2: {generate_password(length)}"
            )

            self.password3.config(
                text=f"Password 3: {generate_password(length)}"
            )

        except ValueError:
            self.error_label.config(
                text="Please enter a valid number."
            )

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = PasswordGenerator()
    app.run()