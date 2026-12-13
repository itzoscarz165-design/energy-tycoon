#THIS IS JUST THE WELCOMING CODE
print('Welcome to energy tycoon!')
name = str(input('Enter your name:'))
print('You are the new owner of a small energy company.')
print('Your goal is to create energy plants and generate electricity as much as possible to sell to the consumer')
# THE LOOP/THE ACTUAL GAME STARTS HERE WELL ATLEAST THE MAIN STUFF
while True:

    
    networth = 100000
    electricity = 0
    print(f'Hello C.E.O {name }!')
    name = name.capitalize()
    #THIS IS THE TAB OF THINGS YOU CAN BUILD AND THEIR COST
    print(f'Your current networth is ${networth}')
    print(f'Your current electricity generation is {electricity} units per 15 minutes')
    print('what would you like to build?')
    print('1. Coal burning plant ($50,000):'\
          'This plant will generate 1000 units of electricity per 15 minutes')
    print('2. Hydro-electric plant ($75,000):'\
          'This plant will generate 1500 units of electricity per 15 minutes')
    print('3. Wind turbine farm ($100,000):'\
          'This plant will generate 2000 units of electricity per 15 minutes')
    print('4. Solar panel farm ($150,000):'\
          'This plant will generate 2500 units of electricity per 15 minutes')
    print('5. Nuclear fission power plant ($500,000):'\
          'This plant will generate 3000 units of electricity per 15 minutes')
    print('6. Sell electricity to consumer for $10 per unit')
    print('7.exit')
    choice = int(input('Enter the number corresponding to your choice:   '))
    #THE LOOPS 
    if choice == 1:
        if networth > 50000:
            networth -= 50000
            electricity += 1000
            print('Congrats! You have built a coal burning plant and will generate 1000 unites of electrictiy per 15 minutes')
        else:
            print('Your company does not have enough fund to build this plant')
    elif choice == 2:
        if networth > 75000:
            networth -= 75000
            electricity += 1500
            print('Congrats! You have built a hydro-electric plant and will generate 1500 units of electricity per 15 minutes')
        else:
            print('Your company does not have enough fund to build this plant')
    elif choice == 3:
        if networth >100000:
            networth -= 100000
            electricity += 2000
            print('Congrats! You have built a Wind-Turbine farm and will generate 2000 units of electricity per 15 minutes')
        else:
            print('Your company does not have enough fund to build this plant ') 
    elif choice == 4:
        if networth > 150000:
            networth  -= 150000
            electricity += 2500
            print('Congrats! You have built a Solar Panel farm and will generate 2500 units of electricity per 15 minutes')
        else:
            print('Your company does not have enough fund to build this plant ')
    elif choice == 5:
        money = electricity * 10
        networth += money 
        print(f'You have sold {electricity} units of electricity and ${money} has been added to your networth')
    elif choice == 6:
        if networth > 500000:
            networth -= 500000
            electricity += 10000
            print('Congrats! You have built a Nuclear fission power plant and will generate 3000 units of electricity per 15 minutes') 
        else:
            print('Your company does not have enough fund to build this plant')
    elif choice == 7:
        print(f'Thank you for playing energy tycoon! \n Your final networth is {networth} and you generated {electricity} units of electricity')
        break                                      
    else :
        print('Invalid choice . Please enter a number between 1 and 7')