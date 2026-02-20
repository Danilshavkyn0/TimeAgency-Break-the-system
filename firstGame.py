import sys
import time

print('Welcome to TimeAgency traveler!')
print('We need workers... Your mission is to travel between galaxies and steal T.I.M.E ')

gONE = 'Andromeda'
gTWO = 'Milky Way'
gTHREE = 'Triangulum'

print('Choose galaxy: 1 -', gONE, ', 2 -', gTWO, ', 3 -', gTHREE)
choice = int(input('Enter number (1, 2, 3): '))

if choice == 1:
    print('You have chosen galaxy named', gONE)
elif choice == 2:
    print('You have chosen galaxy named', gTWO)
elif choice == 3:
    print('You have chosen galaxy named', gTHREE)
else:
    print('Invalid choice')


if choice == 1:
    print('You will deploy in 3 seconds.')
    time.sleep(3)
    print('You have deployed successfully. ')

if choice == 2:
    print('You will deploy in 3 seconds.')
    time.sleep(3)
    print('You have deployed successfully. ')

if choice == 3:
    print('You will deploy in 3 seconds.')
    time.sleep(3)
    print('You have deployed successfully. ')


print('To protect your space ship create pincode')

pincode = input('Enter pincode: ')

print('pincode saved  ')


print('You have started exploring planet and searching for T.I.M.E')
time.sleep(0.5)
print('*walking*')
time.sleep(0.5)
print('*walking*')
time.sleep(0.5)
print('*walking*')
time.sleep(0.5)
print('*walking*')
time.sleep(0.5)

print('You have found a building. You enter in...')
print('On the floor you have found T.I.M.E')
print('But its already too lait to return back to ship. You decided to spend night in the building you found.')
time.sleep(3)
print('You just herd steps outside!')
print('Do you want to check what or who was outside?')
print('enter ye or n')
yesorno = input()
if yesorno == 'ye':
    print('Will you take a knife with you?')
    knife = input('enter ye or n:')
    if knife == 'ye':
        print('Good choice. Outside you have met an wild animal. It has started attacking you but you killed it with a knife')
    else:
        print('You have met wild animal outside. It has killed you. Mission failed. Restart the game')

if yesorno == 'n':
    print('Because you didnt go outside am creature inside the builidng has killed you. Mission failed. Restart the game')
else:
    print('Night has ended. Time to return home.')
    print('Enter password from your space ship:')
    password = input()
    if password == pincode:
        print('Valid password.')
        validpass = True
    else:
        print('Invalid password. Restart the game.')
        if validpass == True:
            print('you enter your space ship. On radio you recieved message from TimeAgency: Hello worker. By reports we got we have founded out that you have done illigal activities. Please visit our station in this 24 hours by earth time. - TimeAgency ')
            print('What do they want? What illigal activities. What will they do?')
            print('Do you want to visit their station or you want to escape them and be free?')
            escapechoose = input('Do you want to visit their station? visit or escape:')
            if escapechoose == 'visit':
                print('You entered TimeAgency staion. They took T.I.M.E you had. They terminaded you. Restart the game. ')
if escapechoose == 'escape':
                print('You escaped to far galaxy. You joined one of the free dome fighters. You liked your life.')



