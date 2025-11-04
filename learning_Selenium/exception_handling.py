"""
try:
    p = int(input("Enter the 1st no.:"))
    q = int(input("Enter the 2nd no.:"))
    if q == 0:
        # raise ZeroDivisionError
        raise Exception("The Denominator cannot be Zero")
    print(p/q)

except Exception as e:
    print(e)
    print("In the except block")

else:
    print("Nothing to do")

finally:
    print("This is always executed. The program is done")
"""
"""
class UnderageError(Exception):
    pass

try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise UnderageError("Age must be 18 or above!")
except UnderageError as e:
    print("❌ Custom Exception:", e)
except ValueError:
    print("❌ Please enter a valid number.")
else:
    print("✅ You are eligible.")
finally:
    print("Age check complete.")
"""
"""
def test_return():
    try:
        print("From Try")
    finally:
        print("From Finally")

print(test_return())
"""
