from faker import Faker
from openpyxl import Workbook
wb = Workbook()
ws = wb.active()
fake_data = Faker()
#
# for i in range(1,11):


print(fake_data.name())