import random
num1 = int(input('Give me a number\n'))
num2 = int(input('Give me another number\n'))

op = random.randint(0,2)

op_list = ['+', '-', '*']

if op == 0:
    rhs = num1 + num2
if op == 1:
    rhs = num1 - num2
if op == 2:
    rhs = num1 * num2


print('Can you tell me the missing operator\n')
qn = str(num1) + '__' + str(num2) + ' = ' + str(rhs) + '\n'
answer = input(qn)

if answer == op_list[op]:
    print('Good job')
else:
    print('incorrect')

print()
num3 = random.randint(1, 100)
print(num3)

op2 = random.randint(0, 1)

if op2 == 0:
    rhs = num1 + num2 + num3
if op2 == 1:
    rhs = num1 - num2 - num3



print('Can you tell me the missing operator\n')

qn = str(num1) + '__' + str(num2) + '__' + str(num3) + ' = ' + str(rhs) + '\n'
answer = input(qn)

if answer == op_list[op2]:
    print('Good job')
else:
    print('incorrect')


