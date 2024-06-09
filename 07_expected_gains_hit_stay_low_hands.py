from values import dealer_probs, expected_gain_stay, expected_gain_optimal_SOFT, expected_gain_optimal_HARD

prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 11: 1/13
}

# fmt: off
player_hands = ['10', '9', '8', '7', '6', '5', '4']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']

gain_table = [[0]*10 for _ in range(7)]

def get_ev_value_from_table(dealer_upcard, player_total):
    # Mapping dealer_upcard and player_total to the indices in gain_table
    dealer_upcard_to_index = {'2': 0, '3': 1, '4': 2, '5': 3,
                              '6': 4, '7': 5, '8': 6, '9': 7, '10': 8, 'A': 9}
    player_total_to_index =  {'10': 0, '9': 1, '8': 2, '7': 3, '6': 4, '5': 5, '4': 6}

    dealer_index = dealer_upcard_to_index[dealer_upcard]
    player_index = player_total_to_index[player_total]

    return gain_table[player_index][dealer_index]



def calculate_ev(player_total_str, dealer_upcard_str):
    expected_value_hit = 0

    for card, card_prob in prob_cards.items():
        new_player_total = int(player_total_str) + card

        if new_player_total == 21:
            expected_value_hit += card_prob * expected_gain_stay[dealer_upcard_str]['21']
        else:
            if card == 11:
                expected_value_hit += card_prob * expected_gain_optimal_SOFT[dealer_upcard_str][str(new_player_total)]
            elif new_player_total > 10:
                expected_value_hit += card_prob * expected_gain_optimal_HARD[dealer_upcard_str][str(new_player_total)]
            else:
                expected_value_hit += card_prob * get_ev_value_from_table(dealer_upcard_str, str(new_player_total))

    return expected_value_hit


def main():

    for dealer_upcard in dealer_upcards:
        for player_total in player_hands:
            if get_ev_value_from_table(dealer_upcard, player_total) == 0:
                player_index = player_hands.index(player_total)
                dealer_index = dealer_upcards.index(dealer_upcard)
                gain_table[player_index][dealer_index] = calculate_ev(player_total, dealer_upcard)

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table):
        print(f"{hand}\t" + "\t".join(map(lambda x: f"{x:.4f}", row)))


if __name__ == "__main__":
    main()
