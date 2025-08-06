member = ['Tanaka', 'Suzuki', 'Sato', str(input("Enter someone name: "))]
score = [55, 84, 92, int(input("Enter someone score: "))]

score3 = dict(zip(member, score))

Hobbies = {
    'Tanaka' : {'gaming', 'reading'},
    'Suzuki' : {'gaming', 'sports'},
    'Sato' : {'reading', 'sports'},
    member[3]: {input("Enter your hobbies: ")}
}

common_hobbies = (Hobbies['Tanaka'] | Hobbies['Suzuki'] | Hobbies['Sato']) & Hobbies[member[3]]
print(f'someone’s common hobbies with Tanaka, Suzuki, and Sato are: {common_hobbies}')

total = sum(list(score3.values()))/len(list(score3.values()))

select_member = [int(input("Enter your prefered member index (0-3): "))]

print(f'If you are {member[select_member[0]]}, your score would be {score[select_member[0]]}, Average score is {total}')

#test1
name = input("Enter your name: ")
test_score = [int(input("Enter your language score: ")), 
              int(input("Enter your math score: ")), 
              int(input("Enter your science score: ")),
              int(input("Enter your social studies score: ")),
              int(input("Enter your English score: "))]
Sum = sum(test_score)
Average = Sum / len(test_score)
print(f'Your average score is {Average}, and your total score is {Sum}.')

#test2
Hobbies_first = {'sports', 'reading', 'gaming', 'cooking', 'traveling'}
Hobbies_second = {'climbing', 'gambling', 'watching movies', 'skiing', 'swimming'}
Hobbies_third = {'hiking', 'painting', 'photography', 'dancing', 'singing'}

Hobbies_muself = {input('please enter your hobbies(1): '), 
                  input('Enter your hobby(2): '),
                  input('Enter your hobby(3): '),
                  input('Enter your hobby(4): '),
                  input('Enter your hobby(5): ')}

matching_first = len(Hobbies_first & Hobbies_muself) / len(Hobbies_first | Hobbies_muself) * 100
matching_second = len(Hobbies_second & Hobbies_muself) / len(Hobbies_second | Hobbies_muself) * 100
matching_third = len(Hobbies_third & Hobbies_muself) / len(Hobbies_third | Hobbies_muself) * 100

print(f'Matching percentage with first person: {matching_first}%')
print(f'Matching percentage with second person: {matching_second}%')
print(f'Matching percentage with third person: {matching_third}%')
