import random


points = {
    "comp": 0,
    "player": 0
}


while True:
    a = random.randint(10, 90)
    b = random.randint(10, 90)
    c = random.randint(10, 25)
    d = random.randint(10, 25)
    op = random.choice(('+', '-', '*', '//'))
    if op == '+':
        ans = a + b
        user = input(f'{a} + {b} = ')
    elif op == '-':
        ans = a - b
        user = input(f'🦄{a} - {b} = ')
    elif op == '*':
        ans = c * d
        user = input(f'🐢{c} * {d} = ')
    elif op == '//':
        ans = c // d
        user = input(f'{c} // {d} = ')
    if user == str(ans):
        print('Верно!🎉🎉')
        points["player"] += 1
    else:
        print('Ты ошибся! Попробуй еще разок😿')
        points["comp"] += 1
    print(f'Счет: {points["player"]}:{points["comp"]}')
