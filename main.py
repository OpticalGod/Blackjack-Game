import random as r

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
human_player = []
computer_player = []
human_count = 0
computer_count = 0
play_count = 0

def card_loader_human():
    global human_player
    human_player += r.choices(cards)

def card_loader_computer():
    global computer_player
    computer_player += r.choices(cards)

def score():
    print("\n"*20)
    print(f"The dealer has {computer_count}")
    print(f"You have {human_count}")

def count(a):
    global human_count
    global computer_count
    if a == human_player:
        human_count = 0
        for i in a:
            human_count += i
    elif a == computer_player:
        computer_count = 0
        for i in a:
            computer_count += i

card_loader_human()
card_loader_computer()

print(f"The dealer has {computer_player[0]}")
print(f"You have {human_player[0]}")

while play_count != 1:
    choice_human = input("If you want to draw another card type 'Hit' "
                         "or keep this card type 'Stand'\n").lower()

    if choice_human == "hit":
        card_loader_human()
        count(human_player)
        count(computer_player)
        if human_player[-1] == 11 and human_count > 21:
            human_player[-1] = 1
            count(human_player)
        score()

        if human_count > 21:
            score()
            print("You Lose!")
            play_count = 1

    elif choice_human == "stand":
        while computer_count < 17:
            play_count = 1
            card_loader_computer()
            count(computer_player)
            if computer_player[-1] == 11 and computer_count > 21:
                computer_player[-1] = 1
                count(computer_player)

        if human_count > computer_count or computer_count > 21:
            score()
            print("You Win!")
        elif human_count == computer_count and computer_count >= 21:
            score()
            print("It is a draw!")
        else:
            score()
            print("Dealer Wins!")

    else:
        print("Invalid input try again!")