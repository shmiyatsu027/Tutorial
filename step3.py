name = input('Enter your name: ')
print(f'Hello, {name}! Welcome to the health test.')

test1 = input('Enter your height in cm: ')

if test1 >= 160 and test1 <= 200:
    print('Your height is within the normal range.')
else:
    print('Incorrect, try again!')

    scores = {'math': 85, 'science': 90, 'english': 88}
    score = input(f'Just in case, I would like to check your score. \
                      {scores} Please add your score: ')
    if score in scores:
        print('Your score is already in the system.')
    else: 
        data = int(input('Please enter your score: '))
        scores[score] = data #ディクショナリーの登録方法

    print(f'{name}’s score is {scores}')
