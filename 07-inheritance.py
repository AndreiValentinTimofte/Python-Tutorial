class File:
    def save(self):
        print(f'saving {self.__class__.__name__} file')


class TxtFile:
    pass


class ExcelFile(File):
    pass


class JsonFile(File):
    pass


class CsvFile(File):
    pass


txt = TxtFile()
excel = ExcelFile()
json = JsonFile()
csv = CsvFile()

files = [txt, excel, json, csv]

for file in files:
    file.save()