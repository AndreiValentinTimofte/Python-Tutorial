from abc import abstractmethod, ABC


class AbstractFile(ABC):
    @abstractmethod
    def save(self):
        pass


class TxtFile(AbstractFile):
    def save(self):
        print('saving text file')


class ExcelFile(AbstractFile):
    def save(self):
        pass


class JsonFile(AbstractFile):
    def save(self):
        print('saving json file')


class CsvFile(AbstractFile):
    def save(self):
        print('saving csv file')


abstract_file = AbstractFile()

txt = TxtFile()
excel = ExcelFile()
json = JsonFile()
csv = CsvFile()

files = [txt, excel, json, csv]

# for file in files:
#     file.save()


def save_files(files: list[AbstractFile]):
    for file in files:
        file.save()



save_files(files)


