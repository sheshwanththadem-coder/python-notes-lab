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