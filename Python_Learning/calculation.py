print("----CALCULATION----")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Floor Division (//)")
print("6. Modulus (%)")

choice = int(input("Enter your choice (1-6): "))

num1 = int (input("Enter first number: "))
num2 = int (input("Enter second number: "))

if choice == 1:
    result = num1 + num2
    print("Addition =", result)

elif choice == 2:
    result = num1 - num2
    print("Subtraction =", result)

elif choice == 3:
    result = num1 * num2
    print("Multiplication =", result)

elif choice == 4:
    if num2 != 0:
        result = num1 / num2
        print("Division =", result)
    else:
        print("Error: Cannot divide by zero")

elif choice == 5:
    if num2 != 0:
        result = num1 // num2
        print("Floor Division =", result)
    else:
        print("Error: Cannot divide by zero")

elif choice == 6:
    if num2 != 0:
        result = num1 % num2
        print("Modulus =", result)
    else:
        print("Error: Cannot divide by zero")

else:
    print("Invalid choice! Please select 1 to 6.")


    