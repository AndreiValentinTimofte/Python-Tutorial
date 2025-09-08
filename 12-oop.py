class Termometer:
    __celsius = "°C"
    __kelvin = "K"
    __fahrenheit = "°F"


    def __init__(self, temp: float = 22.0, unit: str = __celsius):
        self.temp = temp
        self.unit = unit


    @classmethod
    def from_dict(cls, data: dict)-> "Termometer":
        temp = data.get("temp", 22.0)
        unit = data.get("unit", cls.__celsius)
        return cls(temp, unit)
    

    @classmethod
    def from_json(cls, file_name: str)-> "Termometer":
        import json
        with open(file_name, "r") as f:
            data = json.load(f)
        return cls.from_dict(data)


class Celsius(Termometer):
    def __init__(self, temp: float = 22.0):
        super().__init__(temp, self._Termometer__celsius)


class Kelvin(Termometer):
    def __init__(self, temp: float = 273.15):
        super().__init__(temp, self._Termometer__kelvin)


class Fahrenheit(Termometer):
    def __init__(self, temp: float = 71.6):
        super().__init__(temp, self._Termometer__fahrenheit)


class StringTermometer(Termometer):
    def __init__(self, str_temp: str = "22.0°C"):
        if str_temp.endswith(self._Termometer__celsius):
            temp: float = float(str_temp[:-len(self._Termometer__celsius)])
            unit: str = self._Termometer__celsius
        elif str_temp.endswith(self._Termometer__kelvin):
            temp = float(str_temp[:-len(self._Termometer__kelvin)])
            unit = self._Termometer__kelvin
        elif str_temp.endswith(self._Termometer__fahrenheit):
            temp = float(str_temp[:-len(self._Termometer__fahrenheit)])
            unit = self._Termometer__fahrenheit
        else:
            raise ValueError("Invalid temperature unit")

        super().__init__(temp, unit)



t1 = Termometer()
t2 = Termometer(34.8)

print(t1.temp, t1.unit)
print(t2.temp, t2.unit)