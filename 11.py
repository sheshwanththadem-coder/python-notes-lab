##Nested IF-ELSE STatement
num =78
if num>0:
    if num > 25:
        if num > 50:
            if num > 75:
                print("the Nested IF-Statement")
                print(f"{num} is grater than 75.\n")
            else:
                print("the Nested IF-ELSE statement")
                print(f"{num}is not greater than 75.\n")
        else: 
            print("the Nested IF-ELSE statement")
            print(f"{num}is not greater than 50.\n")
    else:
        print("the Nested IF-ELSE statement")
        print(f"{num}is not greater than 25.\n")
else:
    print("the Nested IF-ELSE statement")
    print(f"{num}is not greater than 0.\n")

    

