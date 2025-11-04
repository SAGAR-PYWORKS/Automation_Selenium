# f = open("E:\\python selenium notes\\practice\\test_file.txt","w")
# f.write("hy my  name is sagar nayak.")
# f.close()

# f = open("E:\\python selenium notes\\practice\\test_file.txt","r")
# print(f.read())

# f = open("E:\\python selenium notes\\practice\\test_file.txt","a")
# f.write("I am an IT Professional with 3+ years of experience.")
# f.close()


# f = open("E:\\python selenium notes\\practice\\test_file.txt","r")
# m = f.readline()
# print(m)
# f.close()

f = open("E:\\python selenium notes\\practice\\test_file.txt","r+")
print(f.read())
f.write("My father name is NIRANJAN NAYAK.")
f.seek(0,2)
print(f.read())
f.close()
