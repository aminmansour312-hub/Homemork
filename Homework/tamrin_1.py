

def student_1400(name,score_lesson_1,score_lesson_2,score_lesson_3):

    mean = (score_lesson_1 + score_lesson_2 + score_lesson_3)/3

    with open("1400.txt","a") as file:
            file.write(f"{name}{10*' '}{score_lesson_1}{10*' '}{score_lesson_2}{10*' '}{score_lesson_3}{10*' '}{mean} \n")

def student_1401(name,score_lesson_1,score_lesson_2,score_lesson_3):

    mean = (score_lesson_1 + score_lesson_2 + score_lesson_3)/3
    
    with open("1401.txt","a") as file:
            file.write(f"{name}{10*' '}{score_lesson_1}{10*' '}{score_lesson_2}{10*' '}{score_lesson_3}{10*' '}{mean} \n")

n = int(input("number of student : "))


while n:
    name = input("nama : ")
    score_lesson_1 = float(input("score of lesson_1 : "))
    score_lesson_2 = float(input("score of lesson_2 : "))
    score_lesson_3 = float(input("score of lesson_3 : "))
    year = int(input("year : "))
    if year == 1400:
       student_1400(name,score_lesson_1,score_lesson_2,score_lesson_3)
    elif year == 1401: 
        student_1401(name,score_lesson_1,score_lesson_2,score_lesson_3)

    n -= 1