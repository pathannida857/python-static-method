class Student:
    school_name ="occn"
    print(f'{school_name}')
    def __init__(self , name ):
        self.n= name
        Student.school_code =  101
        print(f'{Student.school_name}')

    def show (self ):
            Student.school_city = "jagurity"
            print(f'{Student.school_name,Student.school_code,Student.city_pin}')

    @classmethod 
    def update_school_code(cls,new_code):
            cls.school_code = new_code
            print(f'{cls.school_code}')

Student.city_pin = 951676
obj = Student("nida")
print(f'{obj.n}')
obj.update_school_code(999)
obj.roll=101
obj.show()
print(Student.city_pin, Student.school_name ,Student.school_city)

