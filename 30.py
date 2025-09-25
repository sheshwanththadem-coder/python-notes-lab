f=open("data.txt","r")
#example 
f=open  ("data.txt","w")
f.write("hello,python!\n")
f.close()
#write lines()
f= open("data.txt","w")
f.write lines(["line 1\n","line 2\n","line 3\n"])
f.close()
#reading data from for a file.
f=open("data.txt","r")
print(f.read()) #read entire file
print(f.read(5)) #reads first 5 characters
f.close()
#readline() reads one line at time
f=open("data.txt","r")
print(f.readline()) #first line
print(f.readline()) #second line
f.close()
#readlines() reads all lines and returns a list
f=open("data.txt","r")
print(lines) #['line 1\n','line 2\n','line 3\n']
f.close()
#random access file operarors
#example
f=open("data.txt","r")
print(f.read(5)) #reads first 5 characterts
print("pointer at:",f.tell()) #shows position 
f.seek(0) #moves pointer to beginning




