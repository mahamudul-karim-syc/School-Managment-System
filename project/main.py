from school import School 
from person import Student,Teacher
from subject import Suject
from classroom import ClassRoom

school=School('ABC','Dhaka')
# adding class room
eight=ClassRoom('Eight')
nine=ClassRoom('Nine')
ten=ClassRoom('ten')
 
school.add_clssroom(eight)
school.add_clssroom(nine)
school.add_clssroom(ten)

#adding student
karim=Student('karim',eight)
mahamudul=Student('mahamudul',nine)
simul=Student('simul',ten)
sagor=Student('sagor',ten)

school.student_addmission(karim)
school.student_addmission(mahamudul)
school.student_addmission(simul)
school.student_addmission(sagor)

#adding teacher
abul=Teacher('abul khan')
babul=Teacher('babul khan')
kabul=Teacher('kabul khan')

#adding subject
bangla=Suject('bangla',abul)
physice=Suject('pysice',babul)
chemistry=Suject('chemistry',kabul)
math=Suject('math',kabul)


eight.add_subject(bangla)
eight.add_subject(physice)
eight.add_subject(chemistry)

nine.add_subject(bangla)
nine.add_subject(physice)
nine.add_subject(math)

ten.add_subject(bangla)
ten.add_subject(physice)
ten.add_subject(chemistry)
ten.add_subject(math)

eight.take_semester_final_exam()
ten.take_semester_final_exam()
nine.take_semester_final_exam()
print(school)


