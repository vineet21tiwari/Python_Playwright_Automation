file=open("student.txt","w")

file.write("when e open a file , python creates a connection to that file\n")
file.write("after finishing our work , we should close it\n")
#
# file.write("85")
file.close()
# when e open a file , python creates a connection to that file
# after finishing our work , we should close it
file=open("student.txt","r")
data=file.read()
print(data)

# read() ---> cursor goes to the end

# seek(0)  -----> cursor goes back to the beginning
file.seek(0)
line1 = file.readline()
line2 = file.readline()

print(line1)
# print(line2)
file.seek(0)
lines = file.readlines()
print(lines)
file.close()


with open("student.txt","w") as file:
    file.write("today is sunday")
print(lines)
