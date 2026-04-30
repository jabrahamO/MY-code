import customtkinter as ctk

def login_user():
    username = entry.value()
    print("Logged in as", username)

app = ctk.CTk() #ctk.
app.title = ("Login Form")
app.geometry("400x300")

label = ctk.CTkEntry(app) #ctk.CTkEntry(app)
label.pack()

entry = ctk.CTkEntry(app) #ctk.CTkEntry(app)
entry.pack

button = ctk.CTkButton(app,text="Login", command=login_user)

app.mainloop()