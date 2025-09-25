#the IF-ELSE statements 
num=17
if num%2==0:
    print("the IF-ELSE statement")
    print(f"{num}is an even number.\n")
else:
    print("the IF-ELSE statement ")
    print(f"{num}is an odd number.\n")

marks=int(input("enter your marks"))
if marks>90:
    print("grade A")
elif marks>70:
    print("grade B")
elif marks>50:
    print("grase C")
else:
   print("fail")

   
score =78
if  score >90:
    grade = "A"
elif score >80:
    grade ="B"
elif score >70 :
    grade ="C"
elif score >60:
    grade ="D"
else:
    grade ="F"
print("the IF-ELSE statement")
print(f"A score of {score} gets a grade of {grade}")
print(f"A score of "+str(score)+"gets a grade of"+grade+".\n")