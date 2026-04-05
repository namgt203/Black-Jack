import random

cards_list = [11,2,3,4,5,6,7,8,9,10,10,10,10]


def deal_card():
    """Return a random card from the deck"""
    return random.choice(cards_list)


def adjust_ace(cards):
    """Convert Ace from 11 to 1 if score is over 21"""
    while sum(cards) > 21 and 11 in cards:
        cards[cards.index(11)] = 1


def calculate_score(cards):
    """Return score of a hand"""
    adjust_ace(cards)
    return sum(cards)


def check_blackjack(cards):
    """Check if the hand is a natural blackjack"""
    return sum(cards) == 21 and len(cards) == 2


def compare(user_score, computer_score):
    """Decide the winner"""
    if user_score > 21:
        return "You went over. You lose."
    if computer_score > 21:
        return "Computer went over. You win!"

    if user_score > computer_score:
        return "You win!"
    elif user_score < computer_score:
        return "You lose."
    else:
        return "It's a draw."


def play_game():

    user_cards = []
    computer_cards = []

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    game_over = False

    while not game_over:

        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"\nYour cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if check_blackjack(user_cards) and check_blackjack(computer_cards):
            print("Both have Blackjack. Draw!")
            game_over = True

        elif check_blackjack(user_cards):
            print("Blackjack! You win!")
            game_over = True

        elif check_blackjack(computer_cards):
            print("Computer has Blackjack. You lose.")
            game_over = True

        elif user_score > 21:
            print("You went over. You lose.")
            game_over = True

        else:
            user_choice = input("Type 'y' to get another card, 'n' to pass: ")

            if user_choice == "y":
                user_cards.append(deal_card())
            else:
                game_over = True

    # Dealer's turn
    computer_score = calculate_score(computer_cards)

    while computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    user_score = calculate_score(user_cards)

    print("\nFinal results")
    print(f"Your hand: {user_cards}, final score: {user_score}")
    print(f"Computer hand: {computer_cards}, final score: {computer_score}")

    print(compare(user_score, computer_score))


while input("\nNew Blackjack game? Type 'y' or 'n': ") == "y":
    play_game()