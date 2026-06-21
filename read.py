
employee_file = open("employee.txt","r")#read
print(employee_file.readable())
#print(employee_file.readlines()[1])
for employee in employee_file.readlines():
    print(employee)
employee_file.close()

#open("employee2.txt","w")#write-overwrites anything that is in that file
#open("employee3.txt","a")#append
#open("employee4.txt","r+")#read and write
#read
#readline