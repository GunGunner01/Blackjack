from values import expected_gain_stay, expected_gain_hit_once

player_values = ['20', '19', '18', '17', '16', '15', '14', '13', '12', '11']
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']


def find_thresholds():
    """
    Finds and prints the threshold player values for each dealer upcard where hitting is better than staying.

    The threshold is the player hand value at which the expected gain from hitting once exceeds the expected gain from staying.
    The function iterates through all possible dealer upcards and player hand values, compares the expected gains,
    and determines the threshold for hitting.

    The results are printed to the console, showing the dealer upcard and the corresponding threshold player value for hitting.
    """

    for dealer_upcard in dealer_upcards:
        threshold = None
        for player_value in player_values:
            stay_value = expected_gain_stay[dealer_upcard][player_value if int(
                player_value) > 16 else '16']
            hit_value = expected_gain_hit_once[dealer_upcard][player_value]

            if hit_value > stay_value:
                threshold = player_value
                break

        if threshold:
            print(
                f"Dealer upcard {dealer_upcard}: Threshold player value for hitting is {threshold}")
        else:
            print(
                f"Dealer upcard {dealer_upcard}: No threshold found where hitting is better than staying.")


if __name__ == "__main__":
    find_thresholds()
