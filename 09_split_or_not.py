from values import expected_gain_stay, expected_gain_optimal_HARD, expected_gain_hit_stay_low_hands, expected_gain_double_or_not

prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 11: 1/13
}

# fmt: off
# 12 stands for 2 aces, 20 for 2 10's ...
player_hands = ['12', '20', '18', '16', '14', '12', '10', '8', '6', '4']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']

gain_table = [[0]*10 for _ in range(10)]


def calculate_ev(init_player_total_str, dealer_upcard_str):
    expected_value = 0

    # for card, card_prob in prob_cards.items():
    #     new_player_total = int(init_player_total_str) + card

    #     if new_player_total > 21:
    #         # if player has 11 and recieves an ace he has a hand of 12
    #         new_player_total -= 10

    #     if new_player_total <= 16:
    #         expected_value_double += card_prob * expected_gain_stay[dealer_upcard_str]['16']
    #     else:
    #         expected_value_double += card_prob * expected_gain_stay[dealer_upcard_str][str(new_player_total)]

    # expected_value_double *= 2


    return expected_value

def main():

    for dealer_upcard in dealer_upcards:
        for player_total in player_hands:
            player_index = player_hands.index(player_total)
            dealer_index = dealer_upcards.index(dealer_upcard)
            gain_table[player_index][dealer_index] = calculate_ev(player_total, dealer_upcard)

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table):
        print(f"{hand}\t" + "\t".join(map(lambda x: f"{x:.4f}", row)))


if __name__ == "__main__":
    main()
