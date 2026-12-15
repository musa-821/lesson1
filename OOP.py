class student:
    school = "Asal Institute"

    def __init__(self, name, age, course="software engineering"):
        self.name = name
        self.age = age
        self.course = course

    def display_course(self):
        return f"{self.name} is taking {self.course} course"

    def get_age(self):
        return self._age

    def set_age(self, age):
        if age < 0:
            print("Age cannot be a negative number")
        else:
            self._age = age
    age=property(get_age,set_age)

    def greet_name(self):
        return f"Hello {self.name}"


student_1 = student(
    "musa",
    20,
)
student_2 = student("ali", 22, "computer science")
student_3 = student("ahmed", 21, "cyber security")
print(student_1.name, student_1.age, student_1.course)
print(student_2.name, student_2.age, student_2.course)
print(student_3.name, student_3.age, student_3.course)
print(student_1.display_course())
print(student_2.greet_name())
print(type(student_3))
print(student_1.school)
student_2.name = "halima"
print(student_2.name)
print(getattr(student_1, "email", "not found"))

print(hasattr(student_1, "name"))

# delattr(student_1, "age")
# print(hasattr(student_1, "age"))

student_3.age = -1
print(student_3.age)
