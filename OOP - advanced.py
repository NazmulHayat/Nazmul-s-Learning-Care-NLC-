class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname
    def showpersonaldetail(self):
        print("Name: ", self.firstname + ' ' + self.lastname)


class Student(Person): #you are inheriting the class Person 
    def __init__(self, frstname, lstname, sch, grad):
        Person.__init__(self, frstname, lstname) #running the initiliatization function from the parent class
        self.school = sch
        self.grade = grad
    def showschooldetail(self):
        print("Name of school: ", self.school)
        print("Grade: ", self.grade)



Wasif = Student("Wasif", "Asnan", "PIS", "A2")
Wasif.showpersonaldetail()
Wasif.showschooldetail()


#Parent class -> methods, attributes -> copied to -> Child Class / Derived Class
