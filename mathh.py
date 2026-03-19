import random


points = {
    "comp": 0,
    "player": 0
}


def is_odd(num: int):
    if num % 2 == 0:
        return False
    else:
        return True


while True:
    a = random.randint(10, 90)
    if is_odd(a):
        continue
    b = random.randint(10, 90)
    if is_odd(b):
        continue
    c = random.randint(10, 25)
    if is_odd(c):
        continue
    d = random.randint(10, 25)
    if is_odd(d):
        continue
    op = random.choice(('+', '-', '*', '//'))
    if op == '+':
        ans = a + b
        user = input(f'🐱{a} + 🐈{b} = ')
    elif op == '-':
        ans = a - b
        user = input(f'🦄{a} - 🐴{b} = ')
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
        print(f'Ты ошибся! Правильный ответ был: {ans}. \n'
              f'Попробуй еще разок😿')
        points["comp"] += 1
    print(f'Счет: {points["player"]}:{points["comp"]}')
