# Dealer's hand probabilities as provided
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
    'A': {'Bust': 0.1733, '17': 0.1192, '18': 0.1190, '19': 0.1193, '20': 0.1192, '21': 0.0422, 'BlackJ': 0.3078}
}


def calculate_profit(player_hand, dealer_card):
    outcomes = dealer_hand_probabilities[dealer_card]
    result = 0.0

    # Check the type of player_hand and convert appropriately
    if isinstance(player_hand, str):
        if player_hand == 'BlackJ':
            player_value = 21
        elif player_hand.isdigit():
            player_value = int(player_hand)
        else:
            player_value = 16  # This handles the '<=16' case directly
    else:
        player_value = player_hand  # player_hand is already an integer

    # Loop through dealer outcomes and calculate profit
    for outcome, probability in outcomes.items():
        dealer_total = int(outcome) if outcome.isdigit() else 0

        if outcome == 'Bust' or dealer_total < player_value:
            result += 1 * probability  # Player wins
        elif dealer_total > player_value:
            result -= 1 * probability  # Player loses
        else:
            result += 0 * probability  # Push, no win or loss

    return result


# Initialize the table with specific player hands
player_hands = ['<=16', '17', '18', '19', '20', '21', 'BlackJ']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']
gain_table = [['' for _ in dealer_upcards] for _ in player_hands]

# Populate the table
for i, player_hand in enumerate(player_hands):
    for j, dealer_card in enumerate(dealer_upcards):
        if player_hand == '<=16':
            # Calculate profit for each value from 5 to 16 and take the average
            profit = sum(calculate_profit(total, dealer_card)
                         for total in range(5, 17)) / 12
        else:
            profit = calculate_profit(player_hand, dealer_card)
        gain_table[i][j] = f"{profit:.4f}"

# Print the filled table
print("    " + "\t".join(dealer_upcards))
for hand, row in zip(player_hands, gain_table):
    print(f"{hand}\t" + "\t".join(row))
