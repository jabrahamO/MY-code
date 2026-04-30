"""
Starter file for Event-Driven Programming Demonstration

Program: EventDemo.py
Author: Abraham Jheff Jhoven O.
Date: April 4, 2026
"""
import customtkinter as ctk

class EventDemo(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Event Demo")
        self.geometry("500x400")
        self.create_widgets()

    def create_widgets(self):
        self.status_label = ctk.CTkLabel(
            self,
            text = "No events yet",
            font=("Arial", 16)
        )
        self.status_label.pack(pady=20)

        btn1 = ctk.CTkButton(
            self,
            text="Click Me"
            # TODO: create and attach event handler /
            ,command= self.on_button
        )
        btn1.pack(pady=10)

        self.entry = ctk.CTkEntry(self, placeholder_text="Type here")
        self.entry.pack(pady=10)
        # TODO: Create and attach event handler
        self.entry.bind("<KeyRelease>",self.on_text_type)
        
    
        hover_button = ctk.CTkButton(self, text="Hover Over Me")
        hover_button.pack(pady=10)
        # TODO: Create and attach event handler
        hover_button.bind("<Enter>",self.on_mouse_enter)
        hover_button.bind("<Leave>",self.on_mouse_leave)

        am_button = ctk.CTkButton(self, text="Morning Greeting",command=lambda:self.greet_user("am"))
        am_button.pack(pady = 10)

        pm_button = ctk.CTkButton(self, text="Afternoon Greeting",command=lambda:self.greet_user("pm"))
        pm_button.pack(pady = 10)

        night_button = ctk.CTkButton(self, text="Evening Greeting",command=lambda:self.greet_user(""))
        night_button.pack(pady = 10)
        
    def on_button(self):
        """Callback funtion"""
        self.status_label.configure(text="Button was click")
        
    def on_text_type(self,event):
        text = self.entry.get()
        self.status_label.configure(text=f"You Type A {text}")
        
    def on_mouse_enter(self, event):
        self.status_label.configure(text="Mouse entered the button area")
        
    def on_mouse_leave(self, event):
        self.status_label.configure(text="Mouse left the button area")
    
    def greet_user(self, time):
        if time == "am":
            self.status_label.configure(text= "Good Morning")
        elif time == "pm":
            self.status_label.configure(text= "Good Afternoon")
        else:
            self.status_label.configure(text="Good Evening")
        

if __name__ == "__main__":
    app = EventDemo()
    app.mainloop()