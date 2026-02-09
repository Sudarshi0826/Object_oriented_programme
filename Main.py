import Salary

def main():
    basic_salary = (input("Enter Basic Salary: "))
    if basic_salary.replace (".","").isdigit():
        basic_salary = float(basic_salary)
    allowance = (input("Enter Allowance: "))
    if allowance.replace (".","").isdigit():
        allowance = float(allowance)

    Salary_1 = Salary.Salary(basic_salary,allowance)
    print(Salary_1.calculate_net_salary())
    Salary_2 = Salary.Salary(320000.00, 2000.00)
    print(Salary_2.calculate_net_salary())

if __name__ == "__main__":
    main()
