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
    
    # Slight bias against copycat strategies by choosing a different move with low probability
    if len(history) >= 5 and history[-2][0] == most_common:
        return random.choice([m for m in range(3) if m != beat_most_common])
    
    # Main strategy: play the move that beats the opponent's most-frequent past move.
    return beat_most_common