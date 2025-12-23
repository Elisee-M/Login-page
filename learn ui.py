import tkinter as tk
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

def login():
    usr = username.get()
    pwd = password.get()

    if usr == "Elisee" and pwd == "jefazo":
        message.config(text="Login successful", fg="green")
        message.pack()
    else:
        message.config(text="Login failed", fg="red")
        message.pack()


tk.Button(root, text="Submit", command=login).pack()

root.mainloop()