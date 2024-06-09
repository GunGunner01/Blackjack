from values import dealer_hand_probabilities, expected_gain_dealer_upcard_player_value

# Aces will be counted always as 1, since we start with a hand value of 11.
prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 1: 1/13
}

player_hands = ['20', '19', '18', '17', '16', '15', '14', '13', '12', '11']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']
# gain_table = [['' for _ in dealer_upcards] for _ in player_hands]

# fmt: off
gain_table = [
    [ 0.6397,  0.6502,  0.6614,  0.6704,  0.7046,  0.7733,  0.7917,  0.7584,  0.4353,  0.1463],
    [ 0.3861,  0.4045,  0.4235,  0.4396,  0.4968,  0.6160,  0.5939,  0.2873, -0.0182, -0.1153],
    [ 0.1216,  0.1486,  0.1761,  0.1996,  0.2841,  0.3995,  0.1060, -0.1838, -0.2413, -0.3770],
    [-0.1531, -0.1170, -0.0805, -0.0449,  0.0122, -0.1068, -0.3819, -0.4237, -0.4645, -0.6385],
    [-0.2929, -0.2521, -0.2212, -0.1672, -0.1533, -0.4148, -0.4585, -0.5094, -0.5751, -0.6657],
    [-0.2929, -0.2521, -0.2212, -0.1672, -0.1533,       0,       0,       0,       0,       0],
    [-0.2929, -0.2521, -0.2212, -0.1672, -0.1533,       0,       0,       0,       0,       0],
    [-0.2929, -0.2521, -0.2212, -0.1672, -0.1533,       0,       0,       0,       0,       0],
    [-0.2535, -0.2336, -0.2135, -0.1672, -0.1533,       0,       0,       0,       0,       0],
    [      0,       0,  0.3073,  0.3341,       0,       0,       0,       0,       0,       0]
]


def calculate_ev(player_total, dealer_upcard):
    expected_value_hit = 0
    for card, card_prob in prob_cards.items():
        new_player_total = player_total + card

        if new_player_total > 21:
            expected_value_hit += card_prob * -1  # Verlust bei Überkauf
        else:
            dealer_probs = dealer_hand_probabilities[dealer_upcard]
            for dealer_end_value, dealer_prob in dealer_probs.items():
                if dealer_end_value == 'Bust' or (dealer_end_value.isdigit() and int(dealer_end_value) < new_player_total):
                    expected_value_hit += card_prob * dealer_prob  # Gewinn

                # If dealer has Blackjack we always lose (since non of the payer_total inputs is Blackjack)
                elif dealer_end_value == 'BlackJ' or (dealer_end_value.isdigit() and int(dealer_end_value) > new_player_total):
                    expected_value_hit -= card_prob * dealer_prob  # Verlust

    return expected_value_hit


def main():

    counter = 0

    for j in range(len(dealer_upcards)):
        for i in range(len(player_hands)-1, -1, -1):
            if (gain_table[i][j] == 0):
                gain_table[i][j] = counter
                # gain_table[i][j] = 0.1
                counter += 1
                pass

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table):
        print(f"{hand}\t" + "\t".join(map(lambda x: f"{x:.4f}", row)))


if __name__ == "__main__":
    main()
