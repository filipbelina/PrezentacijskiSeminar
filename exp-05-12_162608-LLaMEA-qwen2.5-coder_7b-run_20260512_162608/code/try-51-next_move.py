import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    
    # If the opponent is using a copycat strategy, slightly adjust to counteract it.
    if len(history) > 3 and all(prev_opp == own_move for prev_opp, own_move in history[-4:]):
        return (most_common + random.choice([-1, 1])) % 3
    
    # The move that beats m is (m - 1) % 3 in our encoding.
    return (most_common - 1) % 3