import tkinter as tk
import time
root = tk.Tk()

root.title("Login")

label = tk.Label(root, text="Username")
label.pack()
username = tk.Entry(root)
username.pack()

label = tk.Label(root, text="Password")
label.pack()
password = tk.Entry(root, show="*")
password.pack()

message = tk.Label(root, text="")
message.pack()

def open_dashboard():
    dashboard = tk.Tk()
    dashboard.title("Dashboard")

    label = tk.Label(dashboard, text="Welcome to dashboard")
    label.pack()

    logout = tk.Button(dashboard, text="Logout", command=login)
    logout.pack()
    dashboard.mainloop()

def login():
    usr = username.get()
    pwd = password.get()

    if usr == "Elisee" and pwd == "jefazo":
        message.config(text="Login successful", fg="green")
        message.pack()
        time.sleep(3)
        root.destroy()
        open_dashboard()

    else:
        message.config(text="Login failed", fg="red")
        message.pack()


tk.Button(root, text="Submit", command=login).pack()

root.mainloop()