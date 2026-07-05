try:
    num1, num2 = eval(input("Enter two numbers, seperated by a comma : "))
    result = num1 / num2
    print("Result is", result)
except ZeroDivisionError:
    print("Division by zero is error !!")
except SyntaxError:
    print("Comma is missing. Enter numbers serperated by comma like 1,2")
except:
    print("Wrong input")
else:
    print("no exceptions")
finally:
    print("this will execute no matter what")