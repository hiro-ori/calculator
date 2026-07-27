Q = input("What math function do you want to do?: ")
Q1 = int(input("Enter the first number: "))
Q2 = int(input("Enter the second number: "))

add = lambda Q1, Q2 : Q1 + Q2
subtract = lambda Q1, Q2 : Q1 - Q2
multiply = lambda Q1, Q2 : Q1 * Q2
division = lambda Q1, Q2 : Q1 / Q2


if Q == "add":
    print(add(Q1, Q2))
elif Q == "subtract":
    print(subtract(Q1, Q2))
elif Q == "multi":
    print(multiply(Q1, Q2))
elif Q == "Div":
    print(division(Q1, Q2))
