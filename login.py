import tkinter as tk
from tkinter import messagebox
import json
import hashlib
import os


class LoginSystem:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Login - Smart Pathfinding")
        self.root.geometry("400x350")

        self.create_widgets()


    def create_widgets(self):

        tk.Label(
            self.root,
            text="Smart Pathfinding Login",
            font=("Arial", 18, "bold")
        ).pack(pady=20)


        tk.Label(
            self.root,
            text="Username"
        ).pack()

        self.username = tk.Entry(
            self.root
        )

        self.username.pack()


        tk.Label(
            self.root,
            text="Password"
        ).pack()

        self.password = tk.Entry(
            self.root,
            show="*"
        )

        self.password.pack()


        tk.Button(
            self.root,
            text="Login",
            width=15,
            command=self.login
        ).pack(pady=10)


        tk.Button(
            self.root,
            text="Sign Up",
            width=15,
            command=self.signup
        ).pack()



    # Password Hashing
    def hash_password(self, password):

        return hashlib.sha256(
            password.encode()
        ).hexdigest()



    # Load Users
    def load_users(self):

        if not os.path.exists("users.json"):

            return {}

        with open(
            "users.json",
            "r"
        ) as file:

            return json.load(file)



    # Save Users
    def save_users(self, users):

        with open(
            "users.json",
            "w"
        ) as file:

            json.dump(
                users,
                file,
                indent=4
            )



    # Signup
    def signup(self):

        user = self.username.get()
        pwd = self.password.get()


        if user == "" or pwd == "":

            messagebox.showwarning(
                "Warning",
                "Please enter username and password"
            )

            return



        users = self.load_users()


        if user in users:

            messagebox.showerror(
                "Error",
                "Username already exists"
            )

            return



        users[user] = self.hash_password(pwd)


        self.save_users(users)


        messagebox.showinfo(
            "Success",
            "Account Created Successfully"
        )



    # Login
    def login(self):

        user = self.username.get()
        pwd = self.password.get()


        users = self.load_users()


        if (
            user in users
            and users[user] == self.hash_password(pwd)
        ):

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )


            self.root.destroy()


            from ui import PathfindingGUI

            app = PathfindingGUI()
            app.run()


        else:

            messagebox.showerror(
                "Error",
                "Invalid Username or Password"
            )



    def run(self):

        self.root.mainloop()