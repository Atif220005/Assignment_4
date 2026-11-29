class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"ID: {self.student_id}")
        print(f"Email: {self.__email}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print(f"Type: {self.get_student_type()}")

    def calculate_result(self, *marks):
        if not marks:
            return "No marks provided"
        average = sum(marks) / len(marks)
        return f"Average: {average:.2f}"

    def get_student_type(self):
        return "Student"


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    def get_student_type(self):
        return "Undergraduate Student"

    def display_info(self):
        super().display_info()
        print(f"Semester: {self.semester}")
        print("-" * 25)


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    def get_student_type(self):
        return "Graduate Student"

    def display_info(self):
        super().display_info()
        print(f"Research Topic: {self.research_topic}")
        print("-" * 25)


ug = UndergraduateStudent("Amina", "UG01", "amina@uni.edu", 20, "CSE", 4)
grad = GraduateStudent("Tariq", "GR01", "tariq@uni.edu", 25, "EEE", "AI in Power Grids")

for student in (ug, grad):
    student.display_info()

print("UG Result:", ug.calculate_result(80, 90))
print("Grad Result:", grad.calculate_result(75, 85, 95))