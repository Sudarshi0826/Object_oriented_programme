from Salary import Salary
from  Employee import Employee

def display_manu():
    print("*****************************************")
    print("************WELCOME**********************")
    print("1. Create Employee")
    print("2. Create Salary")
    print("3. Exit")
    print("*******************************************")

    option = 0
    while True:
       option = input("Enter the option")
       if (option.isdigit() and option in ["1","2","3"]):
           option = int(option)
           break
       else:
           print("valid Input")
    return option
def CreateEmp():
            name = (input ("Enter Employee: "))
            id = (input("Enter Employee ID" ))
            department = (input ("Enter department: "))
            designation = (input ("Enter designation: "))

            emp1 = Employee(name,id,department,designation)
            print (emp1)

def CreateSalary():
    while True:

        basic_salary = (input("Enter Basic Salary: "))
        if basic_salary.replace (".","").isdigit():
            basic_salary = float(basic_salary)
            break
        else:
            print("Enter valid allowance")

    while True :
        allowance = (input("Enter Allowance: "))
        if allowance.replace (".","").isdigit():
               allowance = float(allowance)
        else:
                  print("Enter valid value")
        

def main():
    while True:
     option = display_manu()
     if option == 1:
         CreateEmp()
     elif option == 2:
         CreateSalary()
     elif option ==3:
         print("Exit")


  
if __name__ == "__main__":
    display_manu()
    main()
