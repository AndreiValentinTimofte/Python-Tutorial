from typing import ClassVar
from pydantic import BaseModel, Field, ValidationError, computed_field

class WeightedTuple(BaseModel):
    l: str 
    a: str
    d: str
    s: str
    weight: float = Field(ge=0.0, le=1.0)
    separator: str = " >> "
    instance_count: ClassVar[int] = 0

    def __init__(self, **data):
        super().__init__(**data)
        # Increment class variable after successful validation and initialization
        WeightedTuple.instance_count += 1

    # We stack @computed_field and @property.
    # @property: Makes the method accessible as an attribute (wt.lads).
    # @computed_field: Registers 'lads' as a field with Pydantic, so it's
    # included in serialization (like .model_dump()) and validation.
    @computed_field
    @property
    def lads(self) -> str:
        return self.separator.join([self.l, self.a, self.d, self.s])

    def update_from_lads(self, lads: str):
        if isinstance(lads, str) and len(lads) > 0 and lads.count(self.separator) == 3:
            self.l, self.a, self.d, self.s = lads.split(self.separator)
        else:
            raise ValueError("Invalid lads value")
        
    def __str__(self):
        return self.lads


wt = WeightedTuple(l="ciao", a="mi", d="chiamo", s="Letsgosky", weight=0.9)
print(wt.lads)

# Use .model_dump() to see all fields, including the computed 'lads' field
print(f"Model dump (includes 'lads'): {wt.model_dump()}")

print(wt)
print(str(wt))
print(repr(wt))

print(f"Instance count before creating a new one: {WeightedTuple.instance_count}")
wt2 = WeightedTuple(l="another", a="four", d="words", s="here", weight=0.5)
print(f"Instance count after creating a new one: {WeightedTuple.instance_count}")
print(f"Accessing from instance 1: {wt.instance_count}")
print(f"Accessing from instance 2: {wt2.instance_count}")

# Test validation
print("\n--- Testing validation ---")
try:
    # Pydantic raises ValidationError for failed validation
    invalid_wt = WeightedTuple(l="invalid", a="data", d="with", s="bad_weight", weight=1.5)
except ValidationError as e:
    print(f"Successfully caught expected error:\n{e}")


