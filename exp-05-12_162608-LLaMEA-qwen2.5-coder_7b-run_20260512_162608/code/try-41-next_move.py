import random
from collections import Counter


def next_move(history):
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    beat_most_common = (most_common - 1) % 3
    
    # Add randomness to counteract weak opponents
    if random.random() < 0.2:
        return random.randint(0, 2)
    
    return beat_most_common