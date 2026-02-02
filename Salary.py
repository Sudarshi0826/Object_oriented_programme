class Salary:
    def _init_(self,basicSalary,allowancess):
        self.basicSalary =  basicSalary
        self.allowancess =  allowancess




    def calculate_net_salary(self):
            self.Net_salary = self.basicSalary + self.allowancess
            return self.Net_salary
     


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





