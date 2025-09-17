class Salary:
    def __init__(self, pay, bonus):
        self.pay = pay
        self.bonus = bonus


    def annual_salary(self):
        return(self.pay + self.bonus)

class Employee:
    def __init__(self, name, age, sal, bonus):
        self.name = name
        self.age = age
        self.salary = Salary(sal, bonus) #object as an attribute

    def total_sal(self):
        return self.salary.annual_salary()


Emp = Employee('Nazmul', 18, 40000, 1500)

print(Emp.total_sal())
