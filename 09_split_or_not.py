from values import expected_gain_stay, expected_gain_optimal_HARD, expected_gain_optimal_SOFT, expected_gain_hit_stay_low_hands, expected_gain_double_or_not

prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 11: 1/13
}

# fmt: off
# 22 stands for 2 aces, 20 for 2 10's ...
player_hands = ['22', '20', '18', '16', '14', '12', '10', '8', '6', '4']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']

gain_table = [['']*10 for _ in range(10)]


def calculate_ev_with_split_option(init_player_total_str, dealer_upcard_str):
    # 
    # Calculate expected gains WITH splitting
    # 
    expected_gains_split = 0
    card_value_after_split = int(init_player_total_str) / 2

    for card, card_prob in prob_cards.items():
        hand_value_after_split = int(card_value_after_split) + card

        if init_player_total_str == '22':
            # player has 2 aces. We only recieve 1 more card each after splitting. NO BLACKJACK!
            if hand_value_after_split <= 16 or hand_value_after_split == 22:
                expected_gains_split += card_prob * expected_gain_stay[dealer_upcard_str]['16']
            else:
                expected_gains_split += card_prob * expected_gain_stay[dealer_upcard_str][str(hand_value_after_split)]

        else:
            if hand_value_after_split == 21:
                # if we split 2 10's and recieve an ace. NO BLACKJACK!
                expected_gains_split += card_prob * expected_gain_optimal_HARD[dealer_upcard_str]['21']

            elif hand_value_after_split >= 9 and hand_value_after_split <= 11:
                # potentially double
                expected_gains_split += card_prob * expected_gain_double_or_not[dealer_upcard_str][str(hand_value_after_split)]

            elif card == 11:
                expected_gains_split += card_prob * expected_gain_optimal_SOFT[dealer_upcard_str][str(hand_value_after_split)]

            elif hand_value_after_split >= 11:
                expected_gains_split += card_prob * expected_gain_optimal_HARD[dealer_upcard_str][str(hand_value_after_split)]

            else:
                expected_gains_split += card_prob * expected_gain_hit_stay_low_hands[dealer_upcard_str][str(hand_value_after_split)]


    expected_gains_split *= 2

    # 
    # Calculate expected gains WITHOUT splitting
    # 
    if init_player_total_str == '22':
        expected_gains_NO_split = expected_gain_optimal_SOFT[dealer_upcard_str]['12']
    elif int(init_player_total_str) > 11:
        expected_gains_NO_split = expected_gain_optimal_HARD[dealer_upcard_str][init_player_total_str]
    elif init_player_total_str == '10':
        expected_gains_NO_split = expected_gain_double_or_not[dealer_upcard_str][init_player_total_str]
    else:
        expected_gains_NO_split = expected_gain_hit_stay_low_hands[dealer_upcard_str][init_player_total_str]



    # 
    # Return wether its better so Split or not
    # 
    if expected_gains_split > expected_gains_NO_split:
        return 'S'
    return '_'

def main():

    for dealer_upcard in dealer_upcards:
        for player_total in player_hands:
            player_index = player_hands.index(player_total)
            dealer_index = dealer_upcards.index(dealer_upcard)
            gain_table[player_index][dealer_index] = calculate_ev_with_split_option(player_total, dealer_upcard)

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table):
        print(f"{hand}\t" + "\t".join(row))

if __name__ == "__main__":
    main()
