import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    # Determine the opponent's most frequent move.
    opp_moves = [opp for (_, opp) in history]
    most_common_opp_move = Counter(opp_moves).most_common(1)[0][0]

    # The move that beats m is (m - 1) % 3 in our encoding.
    best_response = (most_common_opp_move - 1) % 3
    
    # Copy the last few rounds with a small probability to avoid being exploited by copycat strategies.
    if random.random() < 0.2 and len(history) > 4:
        return history[-1][0]
    
    # Add slight variations with a smaller probability to enhance robustness.
    if random.random() < 0.15:
        return (best_response + random.choice([-1, 1])) % 3
    
    return best_response