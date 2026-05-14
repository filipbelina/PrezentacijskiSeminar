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
    
    # Introduce a slight trend by copying the last few rounds to avoid losing to simple copycat strategies.
    if len(history) > 5 and history[-5][0] == beat_most_common:
        beat_most_common = (beat_most_common + 1) % 3
    
    # Add randomness to counter weak opponents.
    return random.choice([most_common, beat_most_common])