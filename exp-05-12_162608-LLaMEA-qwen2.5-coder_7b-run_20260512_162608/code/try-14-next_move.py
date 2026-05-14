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
    
    # With a small probability, play the beat-most-common move to avoid getting stuck.
    if random.random() < 0.1:
        return beat_most_common
    
    # Otherwise, play uniformly at random except for the most common opponent move.
    remaining_moves = [m for m in range(3) if m != most_common]
    return random.choice(remaining_moves)