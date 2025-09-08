class Base:
    def empty(self):
        print("empty")


class Base2:
    def vuoto(self):
        print("vuoto")


class Derived1(Base):
    pass


class Derived2(Base2):
    pass


class Derived3(Derived1, Derived2):
    pass



d1 = Derived1()
d2 = Derived2()
d3 = Derived3()

d1.empty()
d2.vuoto()
d3.empty()
d3.vuoto()

print(Derived1.__mro__)
print(Derived2.__mro__)
print(Derived3.__mro__)