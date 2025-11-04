import openpyxl

book = openpyxl.load_workbook("C:\\Users\\ASUS\\OneDrive\\Desktop\\S PPT\\Test_Demo.xlsx")
sheet = book.active
cell = sheet.cell(row=1, column=1)
# print(cell.value)
#
# print(sheet.cell(row = 2, column = 2).value)
# print(sheet.max_row, sheet.max_column)
# print(sheet['B5'].value)
#
# for i in range(1,sheet.max_row):
#     print(sheet.cell(row = i , column = 1).value)


# list1 = []
# for i in range(2,sheet.max_row+1):
#     for j in range(1,sheet.max_column+1):
#         list1.append(sheet.cell(row=i, column=j).value)
#         # print(sheet.cell(row = i, column = j).value)
# print(list1)

dict1 = {}


for i in range(2,sheet.max_row + 1 ):
    if sheet.cell(row = i, column = 1).value == 3:
        for j in range(2, sheet.max_column + 1):
            dict1[sheet.cell(row = 1, column = j).value] = sheet.cell(row = i, column = j).value

print(dict1)



