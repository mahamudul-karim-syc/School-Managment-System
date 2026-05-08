from school import School
from person import Teacher
class Suject:
    def __init__(self,name,teacher):
        self.name=name
        self.teacher=teacher
        self.max_mark=100
        self.pass_mark=33
    
    def exam(self,students): #ai kane students list thkbe
        for student in students:
            mark=self.teacher.evaluate_exam()# 1 thke 100 random mark
            student.marks[self.name]=mark
            student.subject_grade[self.name]=School.calculate_grade(mark)
        