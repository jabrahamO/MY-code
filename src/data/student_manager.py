# from src.models.student import Student
from models.student import Student
#student_manager.py
class StudentManager:
    def __init__(self):
        self.students: list[Student] = []

    def add_student(self, student: Student) -> bool:
        if self.find_by_id(student.id):
            return False
        self.students.append(student)
        return True

    def find_by_id(self, student_id: str) -> Student | None:
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def get_all(self) -> list[Student]:
        return self.students

    def update_student(self, student_id: str, updates: dict) -> bool:
        student = self.find_by_id(student_id)
        if not student:
            return False

        if "name" in updates:
            student.name = updates["name"]
        if "age" in updates:
            student.age = updates["age"]
        if "email" in updates:
            student.email = updates["email"]

        return True

    def delete_student(self, student_id: str) -> bool:
        student = self.find_by_id(student_id)
        if not student:
            return False

        self.students.remove(student)
        return True

    def count(self) -> int:
        return len(self.students)