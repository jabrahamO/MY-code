from data.student_manager import StudentManager
from ui.main_window import MainWindow

if __name__ == "__main__":
    manager = StudentManager()
    
    app = MainWindow(manager)
    app.mainloop()
