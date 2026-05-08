class School:
    def __init__(self,name,address):
        self.name=name
        self.address=address
        self.teachers={}#{'bangle' teacher object}
        self.class_rooms={}# {'nine' classroom object}
        
    def add_clssroom(self,class_room):
        self.class_rooms[class_room.name]=class_room
        
    def add_teacher(self,subject,teacher):
        self.teachers[subject]=teacher
        
    def student_addmission(self,student):
        classname=student.class_room.name
        self.class_rooms[classname].add_student(student)
        
    @staticmethod
    def calculate_grade(marks):
        if marks>=80 and marks <=100:
            return 'A+'
        elif marks>=70 and marks<80:
            return 'A-'
        elif marks >=60 and marks<70:
            return 'A'
        elif marks >=50 and marks<60:
            return 'B'
        elif marks >=40 and marks<50:
            return 'C'
        elif marks >=33 and marks<40:
            return 'D'
        else:
            return 'F'
        
    
    @staticmethod
    def grade_to_value(grade):
        grade_map={
            'A+':5.00,
            'A':4.00,
            'A-':3.50,
            'B':3.00,
            'C':2.00,
            'D':1.00,
            'F':0.00   
        }
        return grade_map[grade]
    @staticmethod
    def value_to_grade(value):
        if value >= 4.50 and value <=5.00:
            return 'A+'
        elif value >=4.00 and value<=4.50:
            return 'A'
        elif value >=3.50 and value <4.00:
            return 'A-'
        elif value >=3.00 and value<3.50:
            return 'B'
        elif value >= 2.00 and value <3.00:
            return 'C'
        elif value >= 1.00 and value <2.00:
            return 'D'
        else:
            return 'F'
        
    def __repr__(self):
        #all classroom
        for key in self.class_rooms.keys():
            print(key)
            
        #all student
        print(' all student ')
        result=''
        
        for key,value in self.class_rooms.items():
            result+=f'{key.upper()} classrooms student '
            
            for student in value.students:
                result+=f'{student.name}\n'
        print(result)
        #all subject
        subject=' '
        for key,value in self.class_rooms.items():
            subject+=f'{key.upper()} classrooms subject '
            
            for sub in value.subjects:
                subject+=f'{sub.name} \n'
        print(subject) 
        #all techers
        
            
            
        #ass student result
        print('student result')
        for key ,value in self.class_rooms.items():
            for student in value.students:
                for k ,i in student.marks.items():
                    print(student.name ,k , i, student.subject_grade[k])
                print(student.calculatet_final_grade())
        return''        
        
 