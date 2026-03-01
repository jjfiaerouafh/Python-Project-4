#ONLINE LEARNING PLATFORM
from abc import ABC, abstractmethod
# Abstract Class
class Course(ABC):
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration
    @abstractmethod
    def course_details(self):
        pass
# Subclass 1 - Programming Course
class ProgrammingCourse(Course):
    def __init__(self, course_name, duration, language):
        super().__init__(course_name, duration)
        self.language = language
    def course_details(self):
        print("Course Name:", self.course_name)
        print("Duration:", self.duration)
        print("Programming Language:", self.language)
# Subclass 2 - Design Course
class DesignCourse(Course):
    def __init__(self, course_name, duration, software):
        super().__init__(course_name, duration)
        self.software = software
    def course_details(self):
        print("Course Name:", self.course_name)
        print("Duration:", self.duration)
        print("Design Tool:", self.software)
# Subclass 3 - Marketing Course
class MarketingCourse(Course):
    def __init__(self, course_name, duration, specialization):
        super().__init__(course_name, duration)
        self.specialization = specialization
    def course_details(self):
        print("Course Name:", self.course_name)
        print("Duration:", self.duration)
        print("Specialization:", self.specialization)
# Creating Objects
course1 = ProgrammingCourse("Python Development", "3 Months", "Python")
course2 = DesignCourse("Graphic Design", "2 Months", "Photoshop")
course3 = MarketingCourse("Digital Marketing", "4 Months", "SEO & Social Media")
# Display Course Details
courses = [course1, course2, course3]
for course in courses:
    course.course_details()
    print()