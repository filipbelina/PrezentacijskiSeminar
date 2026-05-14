import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    # The move that beats m is (m - 1) % 3 in our encoding.
    beat_most_frequent = (most_common - 1) % 3
    
    # If the opponent is likely to be a copycat, try to exploit it.
    if len(history) > 5 and history[-2][0] == history[-3][0]:
        return (history[-1][1] + 1) % 3
    
    # Add some randomness to avoid being predictable.
    if random.random() < 0.1:
        return beat_most_frequent
    else:
        return random.choice([beat_most_frequent, (beat_most_frequent - 1) % 3, (beat_most_frequent + 1) % 3])