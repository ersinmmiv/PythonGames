import random

card_list_one = [
    "A♥", "2♥", "3♥", "4♥", "5♥", "6♥", "7♥", "8♥", "9♥", "10♥", "J♥", "Q♥", "K♥",
    "A♦", "2♦", "3♦", "4♦", "5♦", "6♦", "7♦", "8♦", "9♦", "10♦", "J♦", "Q♦", "K♦",
    "A♣", "2♣", "3♣", "4♣", "5♣", "6♣", "7♣", "8♣", "9♣", "10♣", "J♣", "Q♣", "K♣",
    "A♠", "2♠", "3♠", "4♠", "5♠", "6♠", "7♠", "8♠", "9♠", "10♠", "J♠", "Q♠", "K♠",
]

card_list_two = card_list_one.copy()
card_list_three = card_list_one.copy()

credits_amount = 2500

player_hand = []
dealer_hand = []
total_hand_player = 0
total_hand_dealer = 0

card_values = {}

player_is_drawing = True


for card in card_list_one:
    rank = card[:-1]

    if rank in ["J", "Q", "K"]:
        value = 10
    elif rank == "A":
        value = 11
    else:
        value = int(rank)

    card_values[card] = value



#_Methods_____________________

def select_random_card():
    random_deck = random.randint(1,3)
    random_index = random.randint(0, len(card_list_one) - 1)
    random_card = ""
    match random_deck:
        case 1:
            random_card = card_list_one.pop(random_index)
        case 2:
            random_card = card_list_two.pop(random_index)
        case 3:
            random_card = card_list_three.pop(random_index)
    return random_card


def deal_card(target):
    print(f"Dealing card to {target}")
    match target:
        case "Player":
            player_hand.append(select_random_card())
            show_hand("Player")
        case "Dealer":
            dealer_hand.append(select_random_card())
            show_hand("Dealer")




def show_hand(target, is_player_finished = False):
    match target:
        case "Player":
            print(f"Player hand: {player_hand}")
            calculate_score(player_hand, target)
            print(f"Total: {total_hand_player} \n")

        case "Dealer":
            if not is_player_finished:
                visible_hand = ["?"] + dealer_hand[1:]
                print(f"Dealer Hand: {visible_hand}")
                calculate_score(visible_hand, target)
                print(f"Total: {total_hand_dealer} \n")
            else:
                print(f"Dealer Hand: {dealer_hand}")
                calculate_score(dealer_hand, target)
                print(f"Total: {total_hand_dealer} \n")



def calculate_score(hand, target):
    total = 0
    ace_count = 0

    for card in hand:
        if card == "?":
            continue

        total += card_values[card]

        if "A" in card:
            ace_count += 1

    while total > 21 and ace_count > 0:
        total -= 10
        ace_count -= 1

    match target:
        case "Player":
            total_hand_player = total
        case "Dealer":
            total_hand_dealer = total


#Main________________________
while True:
    print("Welcome to Blackjack!")
    print(f"Credits amount: {credits_amount}")
    print("Please enter your bet: (Min 10 / Max 1000)")
    player_bet_input = int(input())
    while True:
        if player_bet_input < 10 or player_bet_input > 1000:
            print("Please enter a valid amount: ")
            player_bet_input = int(input())
        else:
            break

    credits_amount -= player_bet_input
    print(f"Your bet amount: {player_bet_input}")
    print(f"Remaining credits: {credits_amount}")
    print()

    playing_table = True

    while playing_table:
        if len(dealer_hand) == 0:
            for _ in range(2):
                deal_card("Dealer")

        if len(player_hand) == 0:
            for _ in range(2):
                deal_card("Player")

        while player_is_drawing:
             print("Hit or Stand? (h/s)")
             player_input_hs = input().lower()
             if player_input_hs == "h":
                 deal_card("Player")
             else:
                 player_is_drawing = False
                 break




