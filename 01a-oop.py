class Reset:
    class_var1: str = "class var 1"


    def __init__(self, instance_var):
        self.instance_var = instance_var
        self.class_var1 = "coppia personale" # non è la stessa variabile di classe, ma è di istanza 
        
    
    def create_class_variable(self):
        Reset.class_var2 = "class var 2"
        self.__class__.class_var3 = "class var 3"


    @classmethod
    def really_create_class_variable(cls):
        cls.class_var4 = "class var 4"
        print(cls, id(cls), hex(id(cls)).upper())
        print(cls.__name__)
    

    def really_create_class_variable1():
        class_var4 = "class var 4"
        print(class_var4)
        print(Reset.__name__)


    def who_is_this(self):
        print(self, id(self), hex(id(self)).upper())
        print(self.instance_var)

    @staticmethod
    def wrong_static_method():
        pass


reset1 = Reset("instance var 1")
reset2 = Reset("instance var 2")

reset1.instance_var
# print(reset1)
# # reset1.who_is_this()

# print(reset2)
# reset2.who_is_this()

# reset1.create_class_variable()

def a():
    pass

# a(5)

# reset1.really_create_class_variable()
Reset.really_create_class_variable1()

reset1.wrong_static_method()



