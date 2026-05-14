# Name: hybrid_strategy
# Description: Plays the move that beats the opponent's most-frequent past move with some probability, otherwise plays randomly.

import random
from collections import Counter

def next_move(history):
    if not history:
        return random.choice([0, 1, 2])

    # Count frequency of each move by the opponent
    opp_moves = [opp_move for _, opp_move in history]
    move_counts = Counter(opp_moves)
    
    # Find the move that beats the most-frequent past move
    beat_most_freq = (move_counts.most_common(1)[0][0] - 1) % 3
    
    # Choose between beating the most frequent move and playing randomly
    if random.random() < 0.7:  # Adjust this probability as needed
        return beat_most_freq
    else:
        return random.choice([0, 1, 2])