from Values import expected_gain_optimal_HARD, expected_gain_stay

# adittional Aces will be counted always as 1
prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 1: 1/13
}

# fmt: off
player_hands = ['20s', '19s', '18s', '17s', '16s', '15s', '14s', '13s', '12s']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']

gain_table_SOFT = [[0] * 10 for _ in range(9)]

def get_ev_value_from_table_soft(dealer_upcard, player_total):
    # Mapping dealer_upcard and player_total to the indices in gain_table_SOFT
    dealer_upcard_to_index = {'2': 0, '3': 1, '4': 2, '5': 3, '6': 4, '7': 5, '8': 6, '9': 7, '10': 8, 'A': 9}
    player_total_to_index = {'20s': 0, '19s': 1, '18s': 2, '17s': 3, '16s': 4, '15s': 5, '14s': 6, '13s': 7, '12s': 8}

    dealer_index = dealer_upcard_to_index[dealer_upcard]
    player_index = player_total_to_index[player_total]

    return gain_table_SOFT[player_index][dealer_index]

def calculate_ev(player_total_str, dealer_upcard_str):
    expected_value_hit = 0

    for card, card_prob in prob_cards.items():
        new_player_total = int(player_total_str.rstrip('s')) + card

        if new_player_total == 21:
            # Check the expected gain in the table
            expected_value_hit += card_prob * expected_gain_optimal_HARD[dealer_upcard_str]['21']

        elif new_player_total > 21:
            # We now have a "HARD" hand
            new_player_total -= 10 # subtract 10, since we now count the ace as 1.
            expected_value_hit += card_prob * expected_gain_optimal_HARD[dealer_upcard_str][str(new_player_total)]
        else:
            # We still have a "SOFT" hand
            expected_value_hit += card_prob * get_ev_value_from_table_soft(dealer_upcard_str, str(new_player_total) + "s")
        pass


    player_total_int = int(player_total_str.rstrip('s'))
    if player_total_int <= 16:
        expected_value_stay = expected_gain_stay[dealer_upcard_str]['16']
    else:
        expected_value_stay = expected_gain_stay[dealer_upcard_str][player_total_str.rstrip('s')]

    if expected_value_stay >= expected_value_hit:
        return expected_value_stay
    return expected_value_hit



def main():

    for dealer_upcard in dealer_upcards:
        for player_total in player_hands:
            player_index = player_hands.index(player_total)
            dealer_index = dealer_upcards.index(dealer_upcard)
            gain_table_SOFT[player_index][dealer_index] = calculate_ev(player_total, dealer_upcard)

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table_SOFT):
        print(f"{hand}\t" + "\t".join(map(lambda x: f"{x:.4f}", row)))


if __name__ == "__main__":
    main()