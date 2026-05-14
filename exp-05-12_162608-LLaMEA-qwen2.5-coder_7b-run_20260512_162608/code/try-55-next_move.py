import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    
    # The move that beats m is (m - 1) % 3 in our encoding.
    next_move = (most_common - 1) % 3
    
    # Add some randomness to avoid being predictable against strategies like Markov_1
    if random.random() < 0.2:
        next_move = random.randint(0, 2)
    
    # Slight bias towards copying the last few rounds to avoid losing to simple copycat strategies
    if len(history) > 5 and history[-1][0] == most_common:
        next_move = (next_move - 1) % 3
    
    return next_move