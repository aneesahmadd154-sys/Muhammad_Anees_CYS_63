totalmarks = int( input("Enter you total_marks:"))
obtain_marks = int(input("Enter your obtain marks: "))
result = (obtain_marks*100)/totalmarks
print(round(result,2))


if result >= 90:
    print("A")
elif result >= 70 :
    print("B")
elif result > 50 :
    print("C")
elif result > 30:
    print("D")
else:
    print("You are Fail")
