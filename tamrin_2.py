# C:\beta\alfa.dat
with open(r"C:\beta\alfa.dat.txt","r") as file:
    file_1 = file.read()

l = file_1.split()
sum = 0
for i in l:
    sum += float(i)
mean = sum/len(l)

near = 20

for i in l:
    if abs(float(i)-mean) < near:
        near = abs(float(i)-mean)


with open(r"C:\Users\TUF\Desktop\new.txt","a") as file_2:
    
    for i in l:
        if abs(float(i)-mean) == near:
            file_2.write(f"{i}* ")
        else:
            file_2.write(f"{i} ")