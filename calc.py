def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

print("My calculator")
choice = input("Choose +, -, * or / : ")
first = float(input("First number: "))
second = float(input("Second number: "))

if choice == "+":
    result = add(first, second)
    print("Answer:", result)
elif choice == "-":
    result = subtract(first, second)
    print("Answer:", result)
elif choice == "*":
    result = multiply(first, second)
    print("Answer:", result)
elif choice == "/":
    if second == 0:
        print("Sorry, you cannot divide by zero.")
    else:
        result = divide(first, second)
        print("Answer:", result)
else:
    print("I do not understand that choice.")