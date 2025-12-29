import random 

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def black_jack():
    for card in cards:
        user_cards = random.sample(cards, 3)
        user_first_total = sum(user_cards[:2])
        user_second_total = sum(user_cards)
        
        computer_cards = random.sample(cards, 2)
        computer_total = sum(computer_cards)

    print(f"Your cards are {user_cards[:2]}, current score: {user_first_total} ")
    print(f"Computer's first card: {computer_cards[:1]} ")
    answer = input("Type 'y' to get another card, type 'n' to pass: ")
    final_user = f"Your cards are {user_cards}, final score: {user_second_total} "
    final_computer = f"Computer's final hand: {computer_cards}, final score: {computer_total}"
  
    continue_game = True

    while continue_game:   
        if answer == 'y':
            print(final_user)
            print(final_computer)
            if 11 in user_cards and user_second_total > 21:
                user_second_total -= 10
                print(f"your new total is {user_second_total} ")
            if computer_total <= 16:
                additional_card = random.choice(cards)
                computer_total += additional_card
                print("Computer had a total less than 16 and must draw another card ")
                print(f"The computer cards are {computer_cards, additional_card}, final score: {computer_total} ")
            if computer_total > 21 and user_second_total <= 21:
                return "You Win"
            elif user_second_total > 21:
                return "you lose"
            elif user_second_total > computer_total:
                return "you win"
            elif user_second_total < computer_total:
                return "You Lose"
            elif user_second_total == computer_total:
                return "It's a draw"
            else:
                return "You lose"
           
        else:
            print(user_first_total)
            print(final_computer)
            if 11 in user_cards and user_second_total > 21:
                user_second_total -= 10
                print(f"your new total is {user_second_total} ")
            if computer_total <= 16:
                additional_card = random.choice(cards)
                computer_total += additional_card
                print("Computer had a total less than 16 and must draw another card ")
                print(f"The computer cards are {computer_cards, additional_card}, final score: {computer_total} ")
            if computer_total > 21 and user_first_total <= 21:
                return "You Win"
            elif user_first_total > 21:
                return "you lose"
            elif user_first_total > computer_total:
                return "you win"
            elif user_first_total < computer_total:
                return "You Lose"
            elif user_first_total == computer_total:
                return "It's a draw"
            else:
                return "You lose"   
    continue_game = False

print(black_jack())

