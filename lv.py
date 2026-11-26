class Student :
    def __init__(self):
        y =20
        print(y)
    def show(self,city):
        self .c = city 
        x = 10 
        print (x)
    @classmethod
    def update (cls):
        a = 40
        print (a)

    @staticmethod
    def independent_with_class():
        b = 50
        print(b)

obj = Student()
obj.show("nagpur")
z=30
print (z)
obj.update()
obj.independent_with_class()