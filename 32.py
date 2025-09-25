#example 1
try:
    X=10/0
except ZeroDivisionError:
    print("X cannot divide by zero")
finally:
    print("V program ended")


#example2 :multiple exceptions
try:
    num =int("abc")
    result =10/0
except ValueError:
    print("X invalid numbers")
except ZeroDivisionError:
    print("X cannot divide by zero")
finally:
    print("V done")

    #example 3
    try:
        f=open ("data.txt")
    except Exception as e:
        print("error:",e)
    finally:
        print("file handling attempted")