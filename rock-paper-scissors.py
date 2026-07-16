from random import choice
is_active = True
options = [1,2,3]
player_wins = 0
computer_wins = 0
draw = 0

def check_option(option):
    if option == "exit":
        return "exit"
    while option:
        if option == "exit":
            return "exit"
        elif option.isdigit():
            if int(option) < 0 or int(option) > 3:     
                print("Option must be a number between 1 and 3")
            else: 
                break
        elif option.isalpha():  
            option = option.upper()
            if option == "ROCK" or option == "PAPER" or option == "SCISSORS":
                break
            else:
                print("Option must be an available option or digit")   
        option = input("Select an option: ").strip()
    return option

while is_active:
    print("🎮 ROCK PAPER SCISSORS GAME")
    print("1.🕹️  Play game")
    print("2.📝 Show Statistics")
    print()
    menu_option = input("Select: ")
    if menu_option == "exit":
        break
    while not menu_option.isdigit() or int(menu_option) < 0 or int(menu_option) > 2:
        if menu_option == "exit":
            break
        else:
            print("Invalid option")
            menu_option = input("Select: ")
    if menu_option == "1":
        is_playing = True
        while is_playing:
            print('')
            print("1.🪨  ROCK")
            print("2.📃 PAPER")
            print("3.✂️  SCISSORS")    
            print()
            option = check_option(input("Select an option: ").strip().lower())

            if option == "exit":
                break

            if option == "1" or option == "ROCK":
                print('')
                print("Player picks:🪨  ROCK")
                print("Computer thinking...")
                print("Computer thinking.....")
                player_choice = 1
                random_pick = choice(options)
                            
                if random_pick == 1:
                    print("Computer picks:🪨  ROCK")
                    print("▶️  DRAW")
                    print('')
                    draw += 1
                elif random_pick == 2:
                    print("Computer picks:📃 PAPER")
                    print("💀 COMPUTER WINS")
                    print('')
                    computer_wins += 1            
                else:
                    print("Computer picks:✂️  SCISSORS")
                    print("✅ PLAYER WINS!!!")
                    print('')
                    player_wins += 1      
                print("Play again?\n1. YES\n2. NO")
                play = input("").strip() 
                while play:
                    if play.upper() == "YES" or play == "1":
                        break
                    elif play.upper() == "NO" or play == "2":
                        is_playing = False
                        break
                    else:
                        print("Invalid: Please choose YES or NO")
                    play = input("").strip().upper()
            elif option == "2" or option == "PAPER":
                print('')
                print("Player picks: 📃 PAPER")
                print("Computer thinking...")
                player_choice = 1
                random_pick = choice(options)
                    
                if random_pick == 1:
                    print("Computer picks:🪨  ROCK")
                    print("✅ PLAYER WINS!!!")
                    print('')
                    player_wins += 1               
                elif random_pick == 2:
                    print("Computer picks:📃 PAPER")
                    print("▶️  DRAW")
                    print('')
                    draw += 1           
                else:
                    print("Computer picks:✂️  SCISSORS")
                    print("💀 COMPUTER WINS")
                    print('')
                    computer_wins += 1      
                print("Play again?\n1. YES\n2. NO")
                play = input("").strip() 
                while play:
                    if play.upper() == "YES" or play == "1":
                        break
                    elif play.upper() == "NO" or play == "2":
                        is_playing = False
                        break
                    else:
                        print("Invalid: Please choose YES or NO")
                    play = input("").strip().upper()
            elif option == "3" or option == "SCISSORS":
                print('')
                print("Player picks:✂️  SCISSORS")
                print("Computer thinking...")
                player_choice = 1
                random_pick = choice(options)
                        
                if random_pick == 1:
                    print("Computer picks:🪨  ROCK")
                    print("💀 COMPUTER WINS")
                    print('')
                    computer_wins += 1                          
                elif random_pick == 2:
                    print("Computer picks:📃 PAPER")
                    print("✅ PLAYER WINS!!!")
                    print('')
                    player_wins += 1                     
                else:
                    print("Computer picks:✂️  SCISSORS")
                    print("▶️  DRAW")
                    print('')
                    draw += 1      
                print("Play again?\n1. YES\n2. NO")
                play = input("").strip() 
                while play:
                    if play.upper() == "YES" or play == "1":
                        break
                    elif play.upper() == "NO" or play == "2":
                        is_playing = False
                        break
                    else:
                        print("Invalid: Please choose YES or NO")
                    play = input("").strip().upper()
    else:
        print('')
        print("GAME STATISTICS")   
        print("---------------")  
        print(f"PLAYER WINS: {player_wins}")   
        print(f"COMPUTER WINS: {computer_wins}")
        print(f"DRAWS: {draw}")  
        print('')
             
    