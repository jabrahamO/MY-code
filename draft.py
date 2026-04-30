import customtkinter as ctk

app = ctk.CTk()
app.title("Play store")
app.geometry("500x400")

app.grid_columnconfigure(0, weight =1)
app.grid_columnconfigure(1, weight =1)

# widgets commom use label, botton
titleLabel = ctk.CTkLabel(app, text="Basic CurtomTkinter Demo")
# titleLabel.pack()
usernameEntry = ctk.CTkEntry(app)
# usernameEntry.pack()

#create label
nameLabel = ctk.CTkLabel(app, text="Name:")
nameLabel.grid(column=0,row=0, sticky="w")
# nameLabel.pack()

#tex input
nameEntry = ctk.CTkEntry(app)
nameEntry.grid(column = 1,row=0,sticky="ew")

emailLabel = ctk.CTkLabel(app, text="Email:")
# emailLabel.pack()
emailLabel.grid(column=0, row=1, sticky="w")
emailEntry = ctk.CTkEntry(app)
# emailEntry.pack()
emailEntry.grid(column=1, row=1, sticky="ew")

buttonFrame = ctk.CTkFrame(app)
# buttonFrame.pack()
buttonFrame.grid(column=0, row=2, columnspan= 3)

btnSubmit = ctk.CTkButton(buttonFrame, text="Submit")
btnSubmit.pack(side="left")
btnClear = ctk.CTkButton(buttonFrame, text="Clear")
btnClear.pack(side="left")
btnDelate = ctk.CTkButton(buttonFrame, text="Delate")
btnDelate.pack(side="left")

# userbutton = ctk.CTkButton(app, text="user button",)
# userbutton.pack()
# usercheckbox = ctk.CTkCheckBox(app, text="CTkCheckbox Button",)
# usercheckbox.pack()
# usercombobox = ctk.CTkComboBox(app,)
# usercombobox.pack()

app.mainloop()


