import numpy as np
import json
from pathlib import Path

class Person:
    
    total_students = 0

    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Student(Person):

    

    def __init__(self, first_name, last_name, student_id):

        Person.total_students += 1

        super().__init__(first_name, last_name)
        self._student_id = student_id
        self._scores = {}
        self._credits = {}

    # نمایش  تمامی نمرات ................................................................................

    @property
    def scores(self):
        student_scores = ""
        counter = 0
        for i , j in self._scores.items():
            counter += 1
            student_scores += f"{counter} - {i} : {j}\n"

        return student_scores
    
    # تبیل نمره ..........................................................................................
    
    @staticmethod
    def convert_to_letter(score):
        if score >= 17: return "A"
        if score >= 14: return "B"
        if score >= 10: return "C"
        return "F"

    # اضافه کردن نمره ...................................................................................

    def add_score(self, course, score): # ==> ورودی برای course باید حتما یک ابجکت باشد
        if 0 <= score <= 20:
            self._scores[course.name] = score
            self._credits[course.name] = course.credits 
        else:
            raise ValueError ("The score must be from 0 to 20 !")
    
    # محاسبه معدل .......................................................................................

    def student_gpa(self): 
        if len(self._scores) == 0:
            return 0
        s = 0
        for i in self._scores:
            s += (self._scores[i] * self._credits[i])
        return  s / sum(self._credits.values())
    
    # کارنامه دانشجو ...................................................................................

    def transcript(self):
        print(f"## Student: {super().__str__()}")
        for i in self._scores:
            print(f"-- {i}: {self._scores[i]}")
        print("$$",f"GPA: {self.student_gpa():.2f}")
    
    # دسترسی اسان به نمرات .............................................................................
    
    def __getitem__(self, course_name):
        return self._scores.get(course_name, "Course not found")
    
    # نمایش اطلاعت دانشجو ...............................................................................

    def __str__(self):
        return f"{super().__str__()}"

class Course:
    def __init__(self, name, credits):
        self.name = name
        self.credits = credits 

class StudentManagement:

    DATA_FILE = Path(__file__).with_name("students.json")

    def __init__(self):
        self.students = [] # ==>  لیست تمامی دانشجو ها که در اون ابجکت های کلاس student قرار میگره
        self.courses = [] # ==> لیست تمامی دروس که در این ابجکت های کلاس courses قرار میگیره

    def save_to_file(self, filename=DATA_FILE):
        data = {
            "courses": [
                {
                    "name": course.name,
                    "credits": course.credits
                }
                for course in self.courses
            ],
            "students": [
                {
                    "first_name": student.first_name,
                    "last_name": student.last_name,
                    "student_id": student._student_id,
                    "scores": student._scores,
                    "credits": student._credits
                }
                for student in self.students
            ]
        }

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)


    def add_student(self, student): # ورودی حتما باید یک ابجکت از کلاس Student باشد
        if isinstance(student, Student):
            self.students.append(student)
            self.save_to_file()
        else:
            raise TypeError("Error: Only Student objects can be added")

    def remove_student(self, student):
        if student in self.students:
            self.students.remove(student)
            Person.total_students -= 1
            self.save_to_file()

            print("Student removed successfully")
        else:
            raise ValueError("Error: Student not found in the system")


    def add_course(self, course): # ورودی حتما باید یک ابجکت از کلاس Course باشد
        if isinstance(course, Course):
            self.courses.append(course)
            self.save_to_file()
        else:
            raise TypeError("Error: Only Course objects can be added")


    def set_score(self, student, course, score):
        
            if student in self.students: # ==> بررسی می‌کنیم که آیا دانشجو در سیستم ما هست یا خیر
                student.add_score(course, score)
                self.save_to_file()
            else:
                raise ValueError("Error: Student not found in the system !")

    def transcript(self, student):
        if student in self.students:
            return student.transcript()
        else:
            return "Error: Student not found in the system !"




    def sort_by_gpa(self):

        arr = self.students.copy()
        n = len(arr)
        
        for i in range(n):
            a = False
            for j in range(0, n - i - 1):
                if arr[j].student_gpa() > arr[j + 1].student_gpa():
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    a = True
        
            if not a:
                break
        return arr


    def gpas_average(self):
        if not self.students:
            return 0
        
        gpa_list = [s.student_gpa() for s in self.students]  # استخراج تمام معدل‌ها در یک لیست
        
        gpa_list_array = np.array(gpa_list)
        return np.mean(gpa_list_array)
    
    

    def get_min_max_gpa(self):
        gpas = np.array([s.student_gpa() for s in self.students])
        if gpas.size == 0: return None # ==> اگه هیچ معدلی ثبت نشده خالی برگردون
        return f"min: {np.min(gpas):.2f}\nmax: {np.max(gpas):.2f}"
    
    def get_gpa_std(self):
        gpas = np.array([s.student_gpa() for s in self.students])
        if gpas.size == 0: return 0 # ==> اگه هیچ معدلی ثبت نشده 0 برگردون
        return np.std(gpas)
    
    def get_pass_fail_stats(self, pass_threshold=10): # ==> قابلیت دادن حداقل نمره قبولی
        gpas = np.array([s.student_gpa() for s in self.students])

        #  در این قسمت نامپای به جای true عدد 1 و به جای false عدد 0 رو قرار میده و جمع میزنه تا تعداد رو به دست بیاره
        passed = np.sum(gpas >= pass_threshold)
        failed = np.sum(gpas < pass_threshold)

        return f"{passed} student passed\n{failed} student failed"
    

