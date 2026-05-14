# Name: improved_frequency_counter_with_copycat_bias
# Description: Plays the move that beats the opponent's most-frequent past move with added randomness and a slight bias towards copying recent moves to counteract copycat strategies.

import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 5:
        return random.randint(0, 2)
    
    # Determine the opponent's most frequent move.
    opp_moves = [opp for (_, opp) in history]
    most_common_opp_move = Counter(opp_moves).most_common(1)[0][0]

    # The move that beats m is (m - 1) % 3 in our encoding.
    best_response = (most_common_opp_move - 1) % 3
    
    # Copy the last few rounds with a small probability to avoid being exploited by copycat strategies.
    if random.random() < 0.2 and len(history) > 2:
        return history[-1][0]
    
    return best_response