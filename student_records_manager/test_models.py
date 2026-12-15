from models import Student, Course
s = Student(1, "Asha", 20)
c = Course(1, "Python")
s.enroll(c.name)
c.add_student(s.record_id)
print(s.to_dict())
print(c.to_dict())
