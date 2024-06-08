dealer_hand_probabilities = {
    '2': {'Bust': 0.3535, '17': 0.1398, '18': 0.1349, '19': 0.1296, '20': 0.1240, '21': 0.1181, 'BlackJ': 0.0000},
    '3': {'Bust': 0.3739, '17': 0.1351, '18': 0.1305, '19': 0.1254, '20': 0.1203, '21': 0.1147, 'BlackJ': 0.0000},
    '4': {'Bust': 0.3944, '17': 0.1307, '18': 0.1259, '19': 0.1215, '20': 0.1164, '21': 0.1111, 'BlackJ': 0.0000},
    '5': {'Bust': 0.4164, '17': 0.1223, '18': 0.1222, '19': 0.1178, '20': 0.1130, '21': 0.1083, 'BlackJ': 0.0000},
    '6': {'Bust': 0.4234, '17': 0.1655, '18': 0.1064, '19': 0.1063, '20': 0.1015, '21': 0.0970, 'BlackJ': 0.0000},
    '7': {'Bust': 0.2624, '17': 0.3684, '18': 0.1379, '19': 0.0786, '20': 0.0787, '21': 0.0740, 'BlackJ': 0.0000},
    '8': {'Bust': 0.2447, '17': 0.1286, '18': 0.3593, '19': 0.1286, '20': 0.0692, '21': 0.0695, 'BlackJ': 0.0000},
    '9': {'Bust': 0.2283, '17': 0.1199, '18': 0.1200, '19': 0.3511, '20': 0.1200, '21': 0.0609, 'BlackJ': 0.0000},
    '10': {'Bust': 0.2120, '17': 0.1115, '18': 0.1117, '19': 0.1114, '20': 0.3421, '21': 0.0345, 'BlackJ': 0.0768},
    'A': {'Bust': 0.1154, '17': 0.1307, '18': 0.1308, '19': 0.1309, '20': 0.1307, '21': 0.0539, 'BlackJ': 0.3076}
}

expected_gain_dealer_upcard_player_value = {
    '2': {'16': -0.2929, '17': -0.1531, '18':  0.1216, '19':  0.3861, '20': 0.6397, '21': 0.8818, 'BlackJ': 1.5000},
    '3': {'16': -0.2521, '17': -0.1170, '18':  0.1486, '19':  0.4045, '20': 0.6502, '21': 0.8852, 'BlackJ': 1.5000},
    '4': {'16': -0.2212, '17': -0.0805, '18':  0.1761, '19':  0.4235, '20': 0.6614, '21': 0.8889, 'BlackJ': 1.5000},
    '5': {'16': -0.1672, '17': -0.0449, '18':  0.1996, '19':  0.4396, '20': 0.6704, '21': 0.8917, 'BlackJ': 1.5000},
    '6': {'16': -0.1533, '17':  0.0122, '18':  0.2841, '19':  0.4968, '20': 0.7046, '21': 0.9031, 'BlackJ': 1.5000},
    '7': {'16': -0.4752, '17': -0.1068, '18':  0.3995, '19':  0.6160, '20': 0.7733, '21': 0.9260, 'BlackJ': 1.5000},
    '8': {'16': -0.5105, '17': -0.3819, '18':  0.1060, '19':  0.5939, '20': 0.7917, '21': 0.9304, 'BlackJ': 1.5000},
    '9': {'16': -0.5436, '17': -0.4237, '18': -0.1838, '19':  0.2873, '20': 0.7584, '21': 0.9393, 'BlackJ': 1.5000},
    '10': {'16': -0.5760, '17': -0.4645, '18': -0.2413, '19': -0.0182, '20': 0.4353, '21': 0.8119, 'BlackJ': 1.3848},
    'A': {'16': -0.7692, '17': -0.6385, '18': -0.3770, '19': -0.1153, '20': 0.1463, '21': 0.3309, 'BlackJ': 1.0386}
}

# Aces will be counted always as 1, since we start with a hand value of 11.
prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 1: 1/13
}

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
                    expected_value_hit -= card_prob * dealer_prob # Verlust

    return expected_value_hit


def main():
    # player_hands = ['20', '19', '18', '17', '16', '15', '14', '13', '12', '11']
    player_hands = ['19', '18', '17', '16', '15', '14', '13', '12', '11']
    dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']
    gain_table = [['' for _ in dealer_upcards] for _ in player_hands]

    for i, hand in enumerate(player_hands):
        for j, upcard in enumerate(dealer_upcards):
            if int(hand) > 21:
                gain_table[i][j] = -1.0
            else:
                gain_table[i][j] = calculate_ev(int(hand), upcard)

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table):
        print(f"{hand}\t" + "\t".join(map(lambda x: f"{x:.4f}", row)))


if __name__ == "__main__":
    main()
