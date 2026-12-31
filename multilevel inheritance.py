 Q15 – Multilevel Inheritance.

 class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
class Student(Person):
    def __init__(self,name,age,roll_no,course):
        super().__init__(name,age)
        self.roll_no=roll_no
        self.course=course
    
class Result(Student):
    def __init__(self, name, age, roll_no, course,marks):
        super().__init__(name, age, roll_no, course)
        self.marks=marks

    def display(self):
        print("name:",self.name)
        print("age:",self.age)
        print("roll_no:",self.roll_no)
        print("course:",self.course)
        print("total:",self.calculate_total())
        print("percentege:",self.calculate_average())
        
    def calculate_total(self):
        return sum(self.marks)
    
    def calculate_average(self):
        return sum(self.marks)/len(self.marks)
    
name=input("enter name:")
age=int(input("enter age:"))
roll_no=int(input("enter roll_no"))
course=input("enter course name:")

marks=[]
for i in range(5):
    mark=float(input(f"enter marks:{i+1}"))
    marks.append(mark)
   
result = Result(name, age, roll_no, course, marks)

result.display()
    
    
    
