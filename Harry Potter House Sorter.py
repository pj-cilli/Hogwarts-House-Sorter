print('The sorting hat is lost, take this test to find your house at Hogwarts.')
Gryffindor = 0
Slytherin = 0
Ravenclaw = 0
Hufflepuff = 0
q = input('When faced with a difficult challenge, you are most likely to... Act, Analyze, Protect, or Control? ')
qq = input('What quality do you value most in yourself... Courage, Intellect, Kindness, or Ambition? ')
qqq = input('In a group task, you naturally... Lead, Think,  Support, or Seize? ')
qqqq = input('Which environent suits you best... Arena, Library, Greenhouse, or Dungeon? ')
qqqqq = input('What drives your actions most... Glory, Curiosity, Loyalty, Success? ')

if q == 'Act':
    Gryffindor += 1
elif q == 'Analyze':
    Ravenclaw += 1
elif q == 'Protect':
    Hufflepuff += 1
elif q == 'Control':
    Slytherin += 1

if qq == 'Courage':
    Gryffindor += 1
elif qq == 'Intellect':
    Ravenclaw += 1
elif qq == 'Kindness':
    Hufflepuff += 1
elif qq == 'Ambition':
    Slytherin += 1
    
if qqq == 'Lead':
    Gryffindor += 1
elif qqq == 'Thinker':
    Ravenclaw += 1
elif qqq == 'Support':
    Hufflepuff += 1
elif qqq == 'Seize':
    Slytherin += 1

if qqqq == 'Arena':
    Gryffindor += 1
elif qqqq == 'Library':
    Ravenclaw += 1
elif qqqq == 'Greenhouse':
    Hufflepuff += 1
elif qqqq == 'Dungeon':
    Slytherin += 1

if qqqqq == 'Glory':
    Gryffindor += 1
elif qqqqq == 'Curiosity':
    Ravenclaw += 1
elif qqqqq == 'Loyalty':
    Hufflepuff += 1
elif qqqqq == 'Success':
    Slytherin += 1

def chosenhouse():
    ch = input('Ah… I see you are not to be left entirely to chance, no… very well then. Tell me, young witch or wizard, which house do you desire to call your own?')
    if ch == 'Gryffindor':
        print('Bold and Daring... GRYFFINDOR!')
    elif ch == 'Slytherin':
        print('Ambitious and Cunning... SLYTHERIN!')
    elif ch == 'Ravenclaw':
        print("Sharp mind and Clean wit...RAVENCLAW!")
    elif ch == 'Hufflepuff':
        print('Loyal and True...HUFFLEPUFF!')
    else:
        pass

if Gryffindor > Slytherin and Gryffindor > Hufflepuff and Gryffindor > Ravenclaw:
    print('Bold and Daring... GRYFFINDOR!')
elif Slytherin > Gryffindor and Slytherin > Hufflepuff and Slytherin > Ravenclaw:
    print('Ambitious and Cunning... SLYTHERIN!')
elif Hufflepuff > Gryffindor and Hufflepuff > Slytherin and Hufflepuff > Ravenclaw:
    print('Loyal and True...HUFFLEPUFF!')
elif Ravenclaw > Gryffindor and Ravenclaw > Slytherin and Ravenclaw > Hufflepuff:
    print("Sharp mind and Clean wit...RAVENCLAW!")
elif Gryffindor == Slytherin:
    chosenhouse()
elif Gryffindor == Ravenclaw:
    chosenhouse()
elif Gryffindor == Hufflepuff:
    chosenhouse()
elif Slytherin == Ravenclaw:
    chosenhouse()
elif Slytherin == Hufflepuff:
    chosenhouse()
elif Ravenclaw == Hufflepuff:
    chosenhouse()
else:
    pass





