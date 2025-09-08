#Python concept
class TxtFile:


    def save(self):
        print('saving text file')


class ExcelFile:


    def save(self):
        print('saving excel file')


class JsonFile:


    def save(self):
        print('saving json file')


class CsvFile:


    def save(self):
        print('saving csv file')


class NoSave:
    pass

txt = TxtFile()
excel = ExcelFile()
json = JsonFile()
csv = CsvFile()

nosave = NoSave()


files = [txt, excel, json, csv, nosave]

for file in files:
    # EAFP
    try:
        file.save()
    except AttributeError:
        print(f"{file.__class__.__name__} does not have a save method")


for file in files:
    # LBYL
    if hasattr(file, 'save'):
        file.save()
    else:
        print(f"{file.__class__.__name__} does not have a save method")
