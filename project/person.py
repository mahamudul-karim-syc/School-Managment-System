import random
from school import School
class Person:
    def __init__(self,name):
        self.name=name
    
class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)    
    
    def evaluate_exam(self):
       # return random.randint(1,100)
        return random.randint(50, 100)
    
    
class Student(Person):
    def __init__(self, name,classroom):
        super().__init__(name)
        self.class_room=classroom # object 
        self.__id=None
        self.marks={}      # {'english': 80}
        self.subject_grade={}    #{'eng':'A'}
        self.grade=None
        
    def calculatet_final_grade(self):
        sum=0
        for grade in self.subject_grade.values():
            point=School.grade_to_value(grade) #5.00 arokm mane
            sum+=point
        if sum==0:
            gpa=0.00
            self.grade='F'
        else:
            gpa=sum /len(self.subject_grade) # total mark vag korbe total subject
            
            self.grade=School.value_to_grade(gpa)
        return f'{self.name} final gride : {self.grade} with GPA ={gpa}'
        
    @property
    def id(self):
        return self.__id
    
    @id.setter
    def id (self,value):
        self.__id=value