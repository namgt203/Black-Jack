import random
import art

cards_list = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

start_game = input("New Blackjack game?: ")

while start_game == "y":
    print(art.logo)

    user_cards = []
    computer_cards = []

    def adjust_ace(cards):
        while sum(cards) > 21 and 11 in cards:
            cards[cards.index(11)] = 1

    def black_jack_check(n1, n2):
        if sum(n1) == 21 or sum(n2) == 21:
            if sum(n1) == 21 and sum(n2) != 21:
                return "Blackjack!, You win!"
            elif sum(n1) == 21 and sum(n2) == 21:
                return "Both has Blackjack. And that's a Draw!"
            else:
                return f"Computer has Blackjack. You lose!"

        elif sum(n1) > 21:
            # while sum(n1) > 21 and 11 in n1:
            #     position = n1.index(11)
            #     n1[position] = 1
            #     return f"Your score is {sum(n1)}, You lose!"
            while sum(n1) > 21 and 11 in n1:
                position = n1.index(11)
                n1[position] = 1
            if sum(n1) > 21:
                return "You went over. You lose!"


    def keep_going():
        go = True
        while go:
            should_continue = input("Type 'y' to get another card, type 'n' to pass: ")
            if should_continue == "y":
                random3 = random.choice(cards_list)
                user_cards.append(random3)
                adjust_ace(user_cards)
                print(f"Your cards: {user_cards}, current score: {sum(user_cards)}")
                print(f"Computer's 1st card: {computer_cards[0]}")

                if sum(user_cards) > 21:
                    print(f"Your score is {sum(user_cards)}, You lose!")
                    go = False

                results = black_jack_check(user_cards, computer_cards)
                if results:
                    print(results)
                else:
                    keep_going()

            else:
                go = False
                while sum(computer_cards) < 17:
                    random4 = random.choice(cards_list)
                    computer_cards.append(random4)
                    adjust_ace(computer_cards)
                print(f"Computer's final hand: {computer_cards}, final score: {sum(computer_cards)}")


                if sum(computer_cards) > 21:
                    if 11 in computer_cards:
                        position = computer_cards.index(11)
                        computer_cards[position] = 1
                        if sum(computer_cards) > 21:
                            print("You win!")
                        else:
                            if sum(computer_cards) > sum(user_cards):
                                print("You lose T.T")
                            elif sum(computer_cards) == sum(user_cards):
                                print("That's a Draw!")
                            else:
                                print("You win!")
                    else:
                        print("You win!")

                elif sum(computer_cards) > sum(user_cards):
                    print("You lose T.T")

                elif sum(computer_cards) == sum(user_cards):
                    print("That's a Draw!")

                else:
                    print("You win!")


    def playing():
        if start_game == "y":
            random1 = random.choices(cards_list, k=2)
            random2 = random.choices(cards_list, k=2)
            for key1 in random1:
                user_cards.append(key1)
            print(f"Your cards: {user_cards}, current score: {sum(user_cards)}")

            for key2 in random2:
                computer_cards.append(key2)
            print(f"Computer's 1st card: {computer_cards[0]}")


    playing()
    result = black_jack_check(user_cards, computer_cards)
    if result:
        print(result)
    keep_going()

    print("\n" * 5)
    start_game = input("New Blackjack game?: ")

