class Student:
    def __init__(self, student_id: str, name: str, age: int, email: str):
        self.id = student_id
        self.name = name
        self.age = age
        self.email = email
        self.grades = []

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "grades": self.grades
        }

    @classmethod
    def from_dict(cls, data: dict):
        student = cls(
            student_id=data["id"],
            name=data["name"],
            age=data["age"],
            email=data["email"]
        )
        student.grades = data.get("grades", [])
        return student