"""
Color Changer


"""
import customtkinter as ctk

class ColorChanger(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Color Changer")
        self.geometry("900x500")
        
        # Display frame
        self.display = ctk.CTkFrame(self, height=150)
        self.display.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Color buttons using lambda
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=10)
        
        colors = ["red", "blue", "green", "yellow", "purple", "orange"]
        
        for color in colors:
            # Lambda captures the current color value
            btn = ctk.CTkButton(
                btn_frame,
                text=color.capitalize(),
                command=lambda c=color: self.change_color(c),
                fg_color=color
            )
            btn.pack(side="left", padx=5)
    
    def change_color(self, color):
        """Change display frame color"""
        self.display.configure(fg_color=color)
        print(f"Changed to {color}")

if __name__ == "__main__":
    app = ColorChanger()
    app.mainloop()