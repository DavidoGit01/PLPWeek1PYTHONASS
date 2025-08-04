num1= float(input("Enter the first number: "))
num2=  float(input("Enter the second number: "))
operation= input("Enter an operation (+, - , * ,/)")

if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}") 
elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}") 
elif operation == "/":
      if num2 !=0:
       result= num1/num2
      else:
       print("oops! you can't divide by Zero.")
else:
   print("Sorry, I don't understand the operation")       


