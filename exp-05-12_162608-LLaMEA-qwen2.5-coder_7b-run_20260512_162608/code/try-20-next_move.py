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
    
    # Avoid playing the same move twice consecutively
    if history and history[-1][0] == next_move:
        other_moves = [move for move, _ in history if move != next_move]
        if other_moves:
            next_move = random.choice(other_moves)
    
    # Add some randomness to avoid being predictable against strategies like Markov_1
    if random.random() < 0.1:
        next_move = random.randint(0, 2)
    
    return next_move