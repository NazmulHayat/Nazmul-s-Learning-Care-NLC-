EmployeeArray = []

try:
    File = open("Employee.txt", "r")

    for x in range(8):
        paycheck = File.readline()
        emp_num = File.readline()
        temp = File.readline() #Bonus value or Job Title
        try:
            Bonus = float(temp)
            Jobtitle = File.readline()
            EmployeeArray.append(Manager(emp_num, paycheck, Jobtitle, Bonus))
            
        except:
            Jobtitle = temp
            EmployeeArray.append(Employee(emp_num, paycheck, Jobtitle))
    
    File.close()

except:
   print("the file doesn't exist")


def EnterHours():
    try:
        File = open("HoursWeek1.txt", "r")

        for x in range(8):
            emp_num = File.readline()
            for Y in range(0, 8): 
                if EmployeeArray[Y].GetEmployeeNumber() == emp_num:
                     EmployeeArray[Y].SetPay(1, float(File.readline()))
        
        File.close()
    except:
        print("Could not find file")











    
