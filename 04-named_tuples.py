from collections import namedtuple

# Define a namedtuple
Point = namedtuple('Point', ['x', 'y'])

# Create a class
class Mypoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y


    def __eq__(self, other):
        return self.x == other.x and self.y == other.y



# Create an instance
p = Point(10, 20)
p.__eq__(Point(10, 20))
p == Point(10, 20)

# Access fields by name
print(p.x)  # Output: 10
print(p.y)  # Output: 20

# Access fields by index (like a regular tuple)
print(p[0])  # Output: 10
print(p[1])  # Output: 20

print(p._asdict())  # Output: {'x': 10, 'y': 20}

WeightedTuple = namedtuple('WeightedTuple', ['lads', 'weight'])

WeightedTuple(lads='olive >> salad >> soup >> salt', weight=0.8)

wt = WeightedTuple('olive >> salad >> soup >> salt', 0.8)

print(wt)
print(str(wt))
print(repr(wt))
print(wt.lads)
print(wt.weight)
print(wt._asdict())




def func(l: list = []):
    l.append(1)
    print(l)


func()
func()
func()



def func_ok(l: list = None):
    if l is None:
        l = []
    l.append(1)
    print(l)


func_ok()
func_ok()
func_ok()



#########################################################################################
# MONKEY PATCHING:
#########################################################################################


def printx(self: Point):
    print(self.x)


Point.printx = printx # Very Important!

p = Point(10, 20)
p.printx()


# MONKEY PATCHING AN INSTANCE:
import types

def printy(self: Point):
    print(self.y)


mp = Mypoint(10, 20)

# This would fail because printy is just a function, not a bound method.
# To make it a method of the instance 'p', you must bind it using types.MethodType.
mp.printy = types.MethodType(printy, mp)
mp.printy()
