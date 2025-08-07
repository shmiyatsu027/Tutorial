name = input('Enter your name: ')
print(f'Hello, {name}! Welcome to the health test.')

test1 = int(input('Enter your height in cm: '))

if test1 >= 160 and test1 <= 200:
    print('Your height is within the normal range.')

elif test1 < 160 and test1 >= 140:
    print('Your height is slightly below the normal range.')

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





#test 3-2
initial = str(input('Enter your initials: '))
if initial == 'K':
    print('Your initials are the same as me.')

point = int(input('Enter your point: '))
if point >= 80 and point < 256:
    print('Your point is within the normal range.')

bmi = float(input('Enter your BMI: '))
if bmi < 20 or bmi > 25:
    print('Your BMI is outside the normal range.')

year = int(input('Enter your prefered number. '))
if year % 4 == 0:
    print('Your preferred number is a leap year.')

day = int(input('Enter your birthday(1-30):'))
if not day == 28 or day == 30 or day == 31:
    print('I got it')


#test 3-3
isError = str(input('Is there an error? (yes/no): '))
n = int(input('Enter a number: '))
if isError == 'no':
    if n < 100:
        print('You have done well.')

number = int(input('Enter a number: '))
if number % 2 == 0:
    print('The number is even.')
else: 
    print('The number is odd.')

Greeting = str(input('Hello! How are you? '))
if Greeting == 'good':
    print('I am glad to hear that!')
    Greeting2 = str(input('What did you do today? '))
    if Greeting2 == 'study':
        print('That’s great! Keep it up!')
        Greeting3 = str(input('Goodbye! See you next time! '))
        if Greeting3 == 'goodbye! Have a nice day!':
            print('Thank you! You too!')
else:
    print('I hope you have a good day!')
