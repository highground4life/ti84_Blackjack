import random

def deal_card():
    # face cards = 10, ace = 11, numbers 2–10
    cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]
    return cards[random.randint(0, len(cards) - 1)]

def calc_score(hand):
    while 11 in hand and sum(hand) > 21:
        hand[hand.index(11)] = 1
    return sum(hand)

def show_hand(player, hand):
    print(player + " hand: " + str(hand) + " Total: " + str(calc_score(hand)))

amount_left = 100
still_playing = True

while still_playing:
    print("*****************************************************")
    print("Welcome to Blackjack when you're bored in math class!")
    print("*****************************************************")
    print()
    print("*****************************************************")
    print("You have $" + str(amount_left))

    player_hand = [deal_card(), deal_card()]
    dealer_hand = [deal_card(), deal_card()]

    bet_amount = float(input("Enter the amount you would like to bet: "))
    if bet_amount > amount_left:
        float(input("Insufficient funds, please enter a valid amount: "))

    show_hand("Your", player_hand)
    print("Dealer's Hand: [" + str(dealer_hand[0]) + ", ?]")
    print("*****************************************************")
    print()
    # player's turn
    while True:
        if calc_score(player_hand) >= 21:
            break

        choice = input("Hit(1) or Stand(2): ").strip()
        if choice == "1":
            player_hand.append(deal_card())
            show_hand("Your", player_hand)
            if calc_score(player_hand) > 21:
                print("You bust!")
                break
        elif choice == "2":
            break
        else:
            print("That is an invalid amount")

    # dealer's turn
    while calc_score(dealer_hand) < 17:
        dealer_hand.append(deal_card())

    print("*****************************************************")
    show_hand("Dealer", dealer_hand)
    show_hand("Your", player_hand)
    print("*****************************************************")

    player_score = calc_score(player_hand)
    dealer_score = calc_score(dealer_hand)

    # winner
    if player_score > 21:
        print("You bust! Dealer wins!")
        amount_left -= bet_amount
    elif dealer_score > 21:
        print("Dealer bust! You win!")
        amount_left += bet_amount * 2
    elif dealer_score > player_score:
        print("You lose!")
        amount_left -= bet_amount
    elif player_score > dealer_score:
        print("You win!")
        amount_left += bet_amount * 2
    else:
        print("It's a tie!")

    if amount_left <= 0:
        print("You're out of money!")
        still_playing = False
    else:
        play_again = input("Would you like to play again? (3 to play, 4 to quit): ")
        if play_again != "3":
            still_playing = False