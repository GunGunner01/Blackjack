import numpy as np

def draw_card():
    # Draws a card with values 2-11 (Jack, Queen, King are 10, Ace can be 1 or 11)
    card = np.random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11])
    return card

def simulate_dealer_hand():
    cards = [draw_card(), draw_card()]
    # Check for Blackjack
    if sum(cards) == 21:
        return "BLACKJACK"
    
    while sum(cards) < 17:
        card = draw_card()
        cards.append(card)
        # If we've gone bust with an Ace counted as 11, we can try counting it as 1
        if sum(cards) > 21 and 11 in cards:
            cards[cards.index(11)] = 1
    if sum(cards) > 21:
        return "Bust"
    else:
        return sum(cards)

# Simulate dealer's hand many times
outcomes = [simulate_dealer_hand() for _ in range(10000000)]
unique_outcomes = set(outcomes)

# Assuming the rest of your simulation code remains the same...

# Initialize dictionaries to count occurrences of each outcome
numerical_outcome_counts = {i: 0 for i in range(17, 22)}  # Initialize counts for numerical outcomes 17-21
textual_outcome_counts = {"BLACKJACK": 0, "Bust": 0}  # Initialize counts for textual outcomes

# Count occurrences of each outcome
for outcome in outcomes:
    if outcome in numerical_outcome_counts:
        numerical_outcome_counts[outcome] += 1
    elif outcome in textual_outcome_counts:
        textual_outcome_counts[outcome] += 1

# Calculate and print probabilities for numerical outcomes
total_simulations = len(outcomes)
for outcome, count in numerical_outcome_counts.items():
    probability = count / total_simulations
    print(f"{outcome}: {probability:.4f}")

# Calculate and print probabilities for textual outcomes
for outcome, count in textual_outcome_counts.items():
    probability = count / total_simulations
    print(f"{outcome}: {probability:.4f}")
