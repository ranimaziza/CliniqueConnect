ch=3
print(ch)
classe="3A9"
print(f"classe : {classe}")

if ch== 3 :
    print("the value is 3")
else:
    print("the value is not 3")
print ("test")

if classe.startswith("3"):
    print("the class starts with 3")

class Person:
    #constructor
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def greet(self):
        print(f"hello, my name is {self.name} and i am {self.age} years old .")
P1 = Person("Alice",30)
P1.greet()

class Student(Person): #heritage
    def __init__(self,name,age):
        super().__init__(name,age)
        self.student_id=student_id 
def greet(self):
    print(f"Hello, my name is {self.name},I am {self.age}years old,and my student ID is {self.student_id}.")