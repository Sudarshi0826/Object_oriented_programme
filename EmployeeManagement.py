from enum import Enum
class status(Enum):
        Active =  "Active"
        Inactive = "Inactive"

class Employee:
    def _init_self(self,name,ID,department,designation,status):
        self.name = name
        self.ID = ID
        self.department = department 
        self.designation = designation
        self.status = status 
EmpName = "Sudarshi"
EmpID = 27040
Empdepartment = "HR"
EmpDesignation = "Manager"
Status = status.Active

EmployeeM = Employee(EmpName,EmpID,Empdepartment,EmpDesignation,Status)








