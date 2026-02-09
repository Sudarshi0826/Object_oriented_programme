class Salary:
    def __init__ (self,basicSalary,allowancess):
        self.basicSalary =  basicSalary
        self.allowancess =  allowancess
    def calculate_net_salary(self):
        self.Net_salary = self.basicSalary + self.allowancess
        return self.Net_salary
    def __str__(self):
        return "Basic Salary: LKR " + self.basicSalary + "allowancess: LKR " + self.allowancess + "Net Salary: " +  self.Net_salary
     






