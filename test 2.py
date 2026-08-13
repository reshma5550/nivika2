try:
 num1 = float(input("Enter the first number: "))
 operator = input("Enter operator (+ , - , / , *): ")
 num2 = float(input("Enter the second number: "))

except ValueError:
     print("That is not a number")

except ZeroDivisionError: 
     print("YOU cannot divide a number by zero")


if operator == "+":
    print(num1 + num2)

elif operator == "-":
    print(num1 - num2)

elif operator == "/":
    print(num1 / num2)

elif operator == "*":
    print(num1 * num2)

else:
    print("Invalid input")
