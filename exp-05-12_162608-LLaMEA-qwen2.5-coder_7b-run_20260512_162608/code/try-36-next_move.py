import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    
    # The move that beats m is (m - 1) % 3 in our encoding.
    beat_most_common = (most_common - 1) % 3
    
    # Introduce randomness to avoid being predictable
    if random.random() < 0.2:
        return random.choice([0, 1, 2])
    
    # Adapt strategy based on opponent's past moves
    if len(history) > 5 and Counter(opp_moves[-5:])[most_common] >= 3:
        # If the most common move has appeared at least 3 times in the last 5 rounds, counteract it.
        return (beat_most_common + 1) % 3
    
    return beat_most_common