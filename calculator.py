# Calculator in Python 

operator = input('Enter an operator : ( = - * / ) : ')
num1 = float(input('Enter the 1st number : '))
num2 = float(input('Enter the 2nd number : '))

if operator == '+':
  result = num1 + num2
  # here round is use for roundof value of any operator and 3 is use for furthur decimal digits after round of value
  # we can use it with any operators
  print(round(result, 3))
elif operator == '-':
  result = num1 - num2
  print(round(result, 3))
elif operator == '*':
  result = num1 * num2
  print(round(result, 3))
elif operator == '/':
  result = num1 / num2
  print(round(result, 3))
else:
 print(f'{operator} is not valid')