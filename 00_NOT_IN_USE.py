deck = [2, 3, 4, 5, 6, 7, 8, 9, 10, 'A']
numOfDifferentCards = len(deck)

def calculate_hand_value(cards):
    # Convert all card values to numbers, with Aces as 11 initially
    values = [11 if card == 'A' else card for card in cards]
    total_value = sum(values)
    
    # If total is over 21 and the hand contains Aces valued at 11, adjust their value to 1
    ace_count = cards.count('A')
    while total_value > 21 and ace_count > 0:
        total_value -= 10  # Adjusting an Ace from 11 to 1
        ace_count -= 1
    return total_value

def draw_additional_card(original_hand):
    new_hands = []
    for card in deck:
        new_hand = original_hand + [card]
        new_hands.append(new_hand)
    return new_hands

for draw_1 in range(numOfDifferentCards):
    for draw_2 in range(numOfDifferentCards):
        hand = [deck[draw_1], deck[draw_2]]
        hand_value = calculate_hand_value(hand)

        if hand_value < 17:
            third_card_hands = draw_additional_card(hand)
            for third_hand in third_card_hands:
                third_hand_value = calculate_hand_value(third_hand)

                if third_hand_value < 17:
                    fourth_card_hands = draw_additional_card(third_hand)
                    for fourth_hand in fourth_card_hands:
                        fourth_hand_value = calculate_hand_value(fourth_hand)

                        if fourth_hand_value < 17:
                            fifth_card_hands = draw_additional_card(fourth_hand)
                            for fifth_hand in fifth_card_hands:
                                fifth_hand_value = calculate_hand_value(fifth_hand)

                                if fifth_hand_value < 17:
                                    sixth_card_hands = draw_additional_card(fifth_hand)
                                    for sixth_hand in sixth_card_hands:
                                        sixth_hand_value = calculate_hand_value(sixth_hand)

                                        if sixth_hand_value < 17:
                                            seventh_card_hands = draw_additional_card(sixth_hand)
                                            for seventh_hand in seventh_card_hands:
                                                seventh_hand_value = calculate_hand_value(seventh_hand)

                                                if seventh_hand_value < 17:
                                                    eighth_card_hands = draw_additional_card(seventh_hand)
                                                    for eighth_hand in eighth_card_hands:
                                                        eighth_hand_value = calculate_hand_value(eighth_hand)

                                                        if eighth_hand_value < 17:
                                                            ninth_card_hands = draw_additional_card(eighth_hand)
                                                            for ninth_hand in ninth_card_hands:
                                                                ninth_hand_value = calculate_hand_value(ninth_hand)
                                                                
                                                                if ninth_hand_value < 17:
                                                                    tenth_card_hands = draw_additional_card(ninth_hand)
                                                                    for tenth_hand in tenth_card_hands:
                                                                        tenth_hand_value = calculate_hand_value(tenth_hand)

                                                                        if tenth_hand_value < 17:
                                                                            eleventh_card_hands = draw_additional_card(tenth_hand)
                                                                            for eleventh_hand in eleventh_card_hands:
                                                                                eleventh_hand_value = calculate_hand_value(eleventh_hand)

                                                                                if eleventh_hand_value < 17:
                                                                                    twelfth_card_hands = draw_additional_card(eleventh_hand)
                                                                                    for twelfth_hand in twelfth_card_hands:
                                                                                        twelfth_hand_value = calculate_hand_value(twelfth_hand)
                                                                                        print(*twelfth_hand, '=', twelfth_hand_value)
                                                                                else:
                                                                                    print(*eleventh_hand, '=', eleventh_hand_value)
                                                                        else:
                                                                            print(*tenth_hand, '=', tenth_hand_value)
                                                                else:            
                                                                     print(*ninth_hand, '=', ninth_hand_value)       
                                                        else:
                                                            print(*eighth_hand, '=', eighth_hand_value)
                                                else:
                                                    print(*seventh_hand, '=', seventh_hand_value)
                                        else:
                                            print(*sixth_hand, '=', sixth_hand_value)
                                else:
                                    print(*fifth_hand, '=', fifth_hand_value)
                        else:
                            print(*fourth_hand, '=', fourth_hand_value)
                else:
                    print(*third_hand, '=', third_hand_value)
        else:
            print(*hand, '=', hand_value)









# ------------------------- Tests ------------------------------------
assert calculate_hand_value(['A', 'A']) == 12, "Test 1 Failed"
assert calculate_hand_value(['A', 'A', 'A']) == 13, "Test 2 Failed"
assert calculate_hand_value(['A', 'A', 'A', 'A']) == 14, "Test 3 Failed"
assert calculate_hand_value(['A', 10]) == 21, "Test 4 Failed"
assert calculate_hand_value(['A', 'A', 10]) == 12, "Test 5 Failed"
assert calculate_hand_value(['A', 3, 3]) == 17, "Test 6 Failed"
assert calculate_hand_value(['A', 'A', 8]) == 20, "Test 7 Failed"
assert calculate_hand_value(['A', 7, 3]) == 21, "Test 8 Failed"
assert calculate_hand_value(['A', 'A', 'A', 'A', 'A']) == 15, "Test 9 Failed"
assert calculate_hand_value(['A', 'A', 2, 2]) == 16, "Test 10 Failed"
assert calculate_hand_value(['A', 'A', 'A', 2, 2]) == 17, "Test 11 Failed"
assert calculate_hand_value(['A', 2, 2, 2]) == 17, "Test 12 Failed"
assert calculate_hand_value(['A', 'A', 'A', 'A', 9]) == 13, "Test 13 Failed"
assert calculate_hand_value(['A', 9, 'A']) == 21, "Test 14 Failed"
assert calculate_hand_value(['A', 5, 'A', 5]) == 12, "Test 15 Failed"
assert calculate_hand_value([4, 'A', 2, 'A']) == 18, "Test 16 Failed"
assert calculate_hand_value(['A', 4, 'A', 4, 'A']) == 21, "Test 17 Failed"
assert calculate_hand_value(['A', 8, 8]) == 17, "Test 18 Failed"
assert calculate_hand_value(['A', 'A', 10, 'A', 9]) == 22, "Test 19 Failed"
assert calculate_hand_value([2, 'A', 2, 'A', 10, 10]) == 26, "Test 20 Failed"
# print("calculate_hand_value Tests passed.")