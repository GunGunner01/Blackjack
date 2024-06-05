import numpy as np

# SIMULATIONS_PER_CARD = 10000000  # approx 25 mins on "good" pc
SIMULATIONS_PER_CARD = 1000  # for quick test purposes

BUST = "BUST"
BLACKJACK = "BLACKJACK"
OUTCOMES_BANK = [BUST, "17", "18", "19", "20", "21", BLACKJACK]


def draw_card():
    return np.random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11])


def simulate_dealer_hand(first_card):
    cards = [first_card, draw_card()]
    if sum(cards) == 21:
        return BLACKJACK

    if sum(cards) == 22:
        cards = [11, 1]

    while sum(cards) < 17:
        card = draw_card()
        cards.append(card)
        if sum(cards) > 21 and 11 in cards:
            cards[cards.index(11)] = 1

    return sum(cards) if sum(cards) <= 21 else BUST


def main():
    first_cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]  # 11 represents an Ace

    print(f"{'First Card':>10}", end='')
    for outcome in OUTCOMES_BANK:
        print(f"{outcome:>10}", end='')
    print()

    for first_card in first_cards:
        print(f"{first_card:>10}", end='')
        simulations_results = [simulate_dealer_hand(
            first_card) for _ in range(SIMULATIONS_PER_CARD)]

        for outcome in OUTCOMES_BANK:
            if outcome.isdigit():  # Numeric outcomes
                probability = simulations_results.count(
                    int(outcome)) / SIMULATIONS_PER_CARD
            else:  # Textual outcomes
                probability = simulations_results.count(
                    outcome) / SIMULATIONS_PER_CARD
            print(f"{probability:>10.4f}", end='')
        print()


if __name__ == "__main__":
    main()
