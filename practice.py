import customtkinter as ctk

app = ctk.CTk()
app.title("Responsive Layout")
app.geometry("700x400")

app.columnconfigure(0,weight=1)
app.columnconfigure(1,weight=4)
app.rowconfigure(0,weight=1)

Frame =ctk.CTkFrame(app)
Frame.grid(column=0,padx=1,pady=1, sticky="news")

menuLabel = ctk.CTkLabel(Frame,text="Menu")
menuLabel.grid(column=0,row=0)

buttonFrame = ctk.CTkFrame(Frame)
buttonFrame.grid(column=0,row=1)

homebutton = ctk.CTkButton(buttonFrame,text="Home")
homebutton.grid(column=0,row=2)

studentbutton = ctk.CTkButton(buttonFrame,text="Students")
studentbutton.grid(column=0,row=3)

settingbutton = ctk.CTkButton(buttonFrame,text="Settings")
settingbutton.grid(column=0,row=4)

Framemain =ctk.CTkFrame(app)
Framemain.grid(column=1,row=0,sticky="news")

mainCALabel = ctk.CTkLabel(Framemain, text="Main Content Area")
mainCALabel.grid(column=2,row=0,sticky="w",pady=5,padx=1)

# context = ctk.CTkLabel(Framemain, text="Content")
# context.grid(column=3,row=0,sticky="w",pady=30,padx=5)

# areaLabel = ctk.CTkLabel(Framemain, text="Area")
# areaLabel.grid(column=4, row=0, sticky="w")

textbox = ctk.CTkTextbox(Framemain,width=800,height=100)
textbox.grid(row=1,column=1,columnspan=3, sticky="e",padx=30,pady=5)


app.mainloop()