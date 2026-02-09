from Salary import Salary
from  Employee import Employee

def display_manu():
    print("*****************************************")
    print("************WELCOME**********************")
    print("1. Create Employee")
    print("2. Create Salary")
    print("3. Exit")
    print("*******************************************")
    option = input("Enter the option")
    if (option.isdigit()):
        option = int(option)
    else:
        print("valid Input")
def main():

    basic_salary = (input("Enter Basic Salary: "))
    if basic_salary.replace (".","").isdigit():
        basic_salary = float(basic_salary)
    allowance = (input("Enter Allowance: "))
    if allowance.replace (".","").isdigit():
        allowance = float(allowance)

    Salary_1 = Salary(basic_salary,allowance)
    print(Salary_1.calculate_net_salary())
    Salary_2 = Salary(320000.00, 2000.00)
    print(Salary_2.calculate_net_salary())

    EmpName = "Sudarshi"
    EmpID = 27040
    Empdepartment = "HR"
    EmpDesignation = "Manager"
  

    Emp1 = Employee(EmpName,EmpID,Empdepartment,EmpDesignation)
    print(Emp1.name)

if __name__ == "__main__":
    display_manu()
    main()
