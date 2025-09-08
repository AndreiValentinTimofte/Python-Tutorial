class WeightedTupleClassic:
    def __init__(self, l, a, d, s, weight, separator = " >> "):
        self.l = l
        self.a = a
        self.d = d
        self.s = s
        self.weight = weight
        self.separator = separator

    
    def get_lads(self):
        return self.separator.join([self.l, self.a, self.d, self.s])
    

    def set_lads(self, lads):
        self.l, self.a, self.d, self.s = lads.split(self.separator)
    

    # lads = property(get_lads, set_lads) 


wtc = WeightedTupleClassic("ciao", "mi", "chiamo", "Letsgosky", 0.9)
print(wtc.get_lads())
    
wtc.set_lads("Oggi >> c'è >> tanto >> sole")
print(wtc.l, wtc.a, wtc.d, wtc.s)

wtc.l = "altro"
print(wtc.get_lads())

print("##############################################################################################################")


class WeightedTupleProperty:
    def __init__(self, l, a, d, s, weight, separator = " >> "):
        self.l = l
        self.a = a
        self.d = d
        self.s = s
        self.weight = weight
        self.separator = separator

    @property
    def lads(self):
        return self.separator.join([self.l, self.a, self.d, self.s])
    
    @lads.setter
    def lads(self, lads):

        if isinstance(lads, str) and len(lads) > 0 and lads.count(self.separator) == 3:
            self.l, self.a, self.d, self.s = lads.split(self.separator)
        else:
            raise ValueError("Invalid lads value")




wtp = WeightedTupleProperty("ciao", "mi", "chiamo", "Letsgosky", 0.9)
print(wtp.lads)

wtp.lads = "Oggi >> c'è >> tanto >> sole"
print(wtp.l, wtp.a, wtp.d, wtp.s)

# Error Check

wtp.lads = "Quattro >> parole >> non corrette"

