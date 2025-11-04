from openpyxl import Workbook
wb = Workbook()

ws = wb.active

# ws['A1'] = "sagar"

test_data = [['Name','City'],['sagar','bhubaneswar'],['priyanka','jajpur'],['babu','jharkhand']]
for data in test_data:
    ws.append(data)
wb.save('test1.xlsx')