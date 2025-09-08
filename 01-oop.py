class Reset():
    count: int = 0

    def __init__(self):
        self.other = 5
        Reset.value = 100

reset = Reset()
reset_new = Reset()

print(Reset.count)
print(reset.count)
print(reset_new.count)

print(id(Reset.count))
print(id(reset.count))
print(id(reset_new.count))

Reset.count = 12
reset.count = 10
reset_new.count = 15

print(Reset.count)
print(reset.count)
print(reset_new.count)

print(id(Reset.count))
print(id(reset.count))
print(id(reset_new.count))


reset.unique = 1000
# print(Reset.unique)
# print(reset.unique)
# print(reset_new.unique)

print(hasattr(Reset, "unique"))
print(hasattr(reset, "unique"))
print(hasattr(reset_new, "unique"))


