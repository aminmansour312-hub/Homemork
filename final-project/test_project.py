from project import *



# ساخت سیستم مدیریت
sm = StudentManagement()

# ساخت درس‌ها
math = Course("Mathematics", 3)
physics = Course("Physics", 2)
chemistry = Course("Chemistry", 4)



# افزودن درس‌ها به سیستم
sm.add_course(math)
sm.add_course(physics)
sm.add_course(chemistry)

# ساخت دانشجوها
s1 = Student("Ali", "Ahmadi", 1)
s2 = Student("parsa", "Mohammadi", 2)
s3 = Student("Reza", "Hosseini", 3)
s4 = Student("Neda", "Karimi", 4)

# افزودن دانشجوها به سیستم
sm.add_student(s1)
sm.add_student(s2)
sm.add_student(s3)
sm.add_student(s4)



# ثبت نمره‌ها
sm.set_score(s1, math, 18)
sm.set_score(s1, physics, 16)
sm.set_score(s1, chemistry, 19)

sm.set_score(s2, math, 14)
sm.set_score(s2, physics, 13)
sm.set_score(s2, chemistry, 15)

sm.set_score(s3, math, 9)
sm.set_score(s3, physics, 11)
sm.set_score(s3, chemistry, 10)

sm.set_score(s4, math, 9)
sm.set_score(s4, physics, 11)
sm.set_score(s4, chemistry, 10)


# # حذف دانشجوی 4
# sm.remove_student(s4)

# #کارنامه دانشجو ها
# sm.transcript(s1)

# #تست مرتب سازی 
# sort_student = sm.sort_by_gpa()
# for student in sort_student:
#     print(f"{student} : {student.student_gpa():.2f}")

# #تست میانگین معدل تمامی دانشجو ها
# gpas_average = sm.gpas_average()
# print(gpas_average)

# #تست کمترین و بیشترین معدل
# get_min_max_gpa = sm.get_min_max_gpa()
# print(get_min_max_gpa)

# #تست انحراف معیار
# get_gpa_std = sm.get_gpa_std()
# print(get_gpa_std)

# #تست قبول شده ها و رد شده ها
# get_pass_fail_stats = sm.get_pass_fail_stats()
# print(get_pass_fail_stats)

# # تست magic method ==> __getitem__
# print(s2["Mathematics"])

# # property تست
# print(s1.scores)

# # تست staticmethod
# print(Student.convert_to_letter(18))



