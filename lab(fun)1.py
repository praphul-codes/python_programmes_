#lab-3(functions)

a=float(input("enter first number:"))
b=float(input("enter second number:"))
op=input("enter operation(+,-,*,/):")
print("arithmetic operations")
print("Addition")
print("Subtraction")
print("Multiplication")
print("Division")

if op=='+':
    print("result=",a+b)
elif op == '-':
    print("result =",a-b)
elif op == '*':
    print("result =",a*b)
elif op == '/':
    print("result =",a/b)
else:
    print("Invalid operation")
