from values import dealer_probs, expected_gain_stay

# Aces will be counted always as 1, since we start with a hand value of 11.
prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 1: 1/13
}

# fmt: off
player_hands = ['21', '20', '19', '18', '17', '16', '15', '14', '13', '12', '11', '10', '9', '8', '7', '6', '5', '4']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']

gain_table = [
    #      2        3        4        5        6        7        8        9       10        A
    [ 0.8818,  0.8852,	0.8889,	 0.8917,  0.9031,  0.9260,	0.9304,	 0.9393,  0.8119,  0.3309], #21
    [ 0.6397,  0.6502,  0.6614,  0.6704,  0.7046,  0.7733,  0.7917,  0.7584,  0.4353,  0.1463], #20
    [ 0.3861,  0.4045,  0.4235,  0.4396,  0.4968,  0.6160,  0.5939,  0.2873, -0.0182, -0.1153], #19
    [ 0.1216,  0.1486,  0.1761,  0.1996,  0.2841,  0.3995,  0.1060, -0.1838, -0.2413, -0.3770], #18
    [-0.1531, -0.1170, -0.0805, -0.0449,  0.0122, -0.1068, -0.3819, -0.4237, -0.4645, -0.6385], #17
    [-0.2929, -0.2521, -0.2112, -0.1672, -0.1533,       0,       0,       0,       0,       0], #16
    [-0.2929, -0.2521, -0.2112, -0.1672, -0.1533,       0,       0,       0,       0,       0], #15
    [-0.2929, -0.2521, -0.2112, -0.1672, -0.1533,       0,       0,       0,       0,       0], #14
    [-0.2929, -0.2521, -0.2112, -0.1672, -0.1533,       0,       0,       0,       0,       0], #13
    [      0,       0,       0, -0.1672, -0.1533,       0,       0,       0,       0,       0], #12
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0], #11
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0], #10
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0], # 9
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0], # 8
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0], # 7
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0], # 6
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0], # 5
    [      0,       0,       0,       0,       0,       0,       0,       0,       0,       0]  # 4
]

def get_ev_value_from_table(dealer_upcard, player_total):
    # Mapping dealer_upcard and player_total to the indices in gain_table
    dealer_upcard_to_index = {'2': 0, '3': 1, '4': 2, '5': 3,
                              '6': 4, '7': 5, '8': 6, '9': 7, '10': 8, 'A': 9}
    player_total_to_index = {'21': 0, '20': 1, '19': 2, '18': 3, '17': 4, '16': 5, '15': 6, '14': 7, '13': 8, '12': 9,
                             '11': 10, '10': 11, '9': 12, '8': 13, '7': 14, '6': 15, '5': 16, '4': 17}

    dealer_index = dealer_upcard_to_index[dealer_upcard]
    player_index = player_total_to_index[player_total]

    return gain_table[player_index][dealer_index]



def calculate_ev(player_total_str, dealer_upcard_str):
    expected_value_hit = 0

    for card, card_prob in prob_cards.items():
        new_player_total = int(player_total_str) + card

        if new_player_total > 21:
            expected_value_hit += card_prob * -1  # Verlust bei Überkauf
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
