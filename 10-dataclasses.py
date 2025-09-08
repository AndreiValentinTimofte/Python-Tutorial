from dataclasses import dataclass, asdict
from typing import ClassVar

@dataclass
class WeightedTuple:
    l: str 
    a: str
    d: str
    s: str
    weight: float
    separator: str = " >> "
    instance_count: ClassVar[int] = 0


    def __post_init__(self):
        WeightedTuple.instance_count += 1

        # Validation logic
        if not 0.0 <= self.weight <= 1.0:
            raise ValueError("Weight must be between 0.0 and 1.0")
        
        # if not isinstance(self.l, str) or not isinstance(self.a, str) or not isinstance(self.d, str) or not isinstance(self.s, str):
        # if not all(isinstance(field, str) for field in [self.l, self.a, self.d, self.s]):  
        if not all(map(lambda field: isinstance(field, str), [self.l, self.a, self.d, self.s])):  
            raise ValueError("All fields must be strings")


    @property
    def lads(self):
        return self.separator.join([self.l, self.a, self.d, self.s])


    @lads.setter
    def lads(self, lads):
        if isinstance(lads, str) and len(lads) > 0 and lads.count(self.separator) == 3:
            self.l, self.a, self.d, self.s = lads.split(self.separator)
        else:
            raise ValueError("Invalid lads value")
        

    def asdict(self):
        return asdict(self)
        

    def __str__(self):
        return self.lads


wt = WeightedTuple("ciao", "mi", "chiamo", "Letsgosky", 0.9)
print(wt.lads)

print(asdict(wt))

print(wt.asdict())

print(wt)
print(str(wt))
print(repr(wt))

print(f"Instance count before creating a new one: {WeightedTuple.instance_count}")
wt2 = WeightedTuple("another", "four", "words", "here", 0.5)
print(f"Instance count after creating a new one: {WeightedTuple.instance_count}")
print(f"Accessing from instance 1: {wt.instance_count}")
print(f"Accessing from instance 2: {wt2.instance_count}")

# Test validation
print("\n--- Testing validation ---")
try:
    invalid_wt = WeightedTuple("invalid", "data", "with", "bad_weight", 1.5)
except ValueError as e:
    print(f"Successfully caught expected error: {e}")