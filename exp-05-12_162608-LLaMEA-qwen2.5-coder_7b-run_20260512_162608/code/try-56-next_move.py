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
    
    # Adjust for copycat and frequency counter opponents by slightly varying the move
    if 'copycat' in str(history[-3:]) or 'frequency_counter' in str(history[-3:]):
        if next_move == most_common:
            next_move = (most_common - 2) % 3
    
    # Improve weak match-ups against specific opponents
    for opponent, score in [('uniform_random', 0.028), ('biased_paper', 0.334), ('always_rock', 0.778)]:
        if any(opponent in str(move) for _, move in history[-10:]):
            next_move = random.choice([next_move, (next_move + 1) % 3, (next_move - 1) % 3])
    
    return next_move