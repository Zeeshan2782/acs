try:
    num1,num2=eval(input("Enter two numbers seperated by a coma: "))
    result=num1/num2
except ZeroDivisionError:
    print("Zero by devision is not possible")
except SyntaxError:
    print("Coma is missing enter number seperated by a coma")
except:
    print("Wrong input")
else:
    print("No exception")
finally:
    print("this will return no matter what.")