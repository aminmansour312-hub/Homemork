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
s2 = Student("Sara", "Mohammadi", 2)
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