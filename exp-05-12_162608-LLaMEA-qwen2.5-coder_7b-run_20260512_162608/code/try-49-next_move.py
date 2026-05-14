import random
from collections import Counter

def next_move(history):
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    
    # Detect copycat strategy
    if len(history) > 4 and all(prev_opp == own_move for prev_opp, own_move in history[-5:]):
        return (most_common + 2) % 3
    
    # Detect if opponent is playing uniformly at random based on the first few rounds
    if len(history) < 6:
        return most_common
    
    # Adjust strategy slightly to counteract other potential strategies
    recent_moves = [opp for _, opp in history[-4:]]
    if Counter(recent_moves).most_common(1)[0][1] == 2:
        return (most_common - 1) % 3
    
    return (most_common - 1) % 3