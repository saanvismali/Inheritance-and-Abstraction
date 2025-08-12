# parent class
class Person(object):
       
       # __init__ is known as the constructor
       def __init__(self, name, idnumber):
           self.name = name
           self.idnumber = idnumber

       def display(self):
                print("Name:", self.name)
                print("ID Number:", self.idnumber)

# child class
class Employee(Person):
         def __init__(self, name, idnumber, salary, post):
             self.salary = salary
             self.post = post

             #invoking the__init__ of the parent class
             Person.__init__(self, name, idnumber)

# creation of an object variable or an instance
a = Employee('penguin', 4645675, 20000, 'Manager')

# calling a function of the class Person using its instance
a.display()