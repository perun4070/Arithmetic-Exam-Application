import random




while True:
    level = int(input('''Which level do you want? Enter a number:\n
                  1 - simple operations with numbers 2-9
                  2 - integral squares of 11-29'''))
    if level == 1 or level == 2:
        break

def simple(lev):
    scr = 0
    for num in range(1,6):
        result = 0
        if lev == 1:
            a = random.randint(2, 9)
            b = random.randint(2, 9)
            c = random.randint(1, 3)
        elif lev == 2:
            a = random.randint(11,29)
            c = 4
        if c == 1:
            result = a + b
            print(f'{a}+{b}')
        if c == 2:
            result = a - b
            print(f'{a}-{b}')
        if c == 3:
            result = a * b
            print(f'{a}*{b}')
        if c == 4:
            result = a * a
            print(a)

        while True:
            user_input = input()
            try:
                float(user_input)
            except ValueError:
                print('Incorrect format.')
                pass
            else:
                break

        if int(user_input) == result:
            print('Right!')
            scr += 1
        else:
            print('Wrong!')

    return scr


score = simple(level)

wrt = input(f'Your mark is {score}/5. Would you like to save the result? Enter yes or no.')
if wrt in ['yes', 'YES', 'y', 'Yes']:
    name = input('What is your name?')
    file = open('results.txt', 'a')
    desc = ''
    if level == 1:
        desc = 'simple operations with numbers 2-9'
    if level == 2:
        desc = 'integral squares of 11-29'
    file.write(f'{name}: {score}/5 in level {level} {desc}')
    file.close()
    print('The results are saved in " results.txt"')