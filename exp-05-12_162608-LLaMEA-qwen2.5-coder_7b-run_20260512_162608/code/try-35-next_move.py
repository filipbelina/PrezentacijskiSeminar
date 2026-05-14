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
    
    # With a small probability, play the move that beats the most-frequent opponent's move
    if random.random() < 0.5:
        return beat_most_common
    
    # Otherwise, play uniformly at random with added randomness to counter weak opponents
    else:
        # Make a slight bias towards playing the move that loses to the most-common move
        lose_to_most_common = (most_common + 1) % 3
        if random.random() < 0.45:
            return beat_most_common
        elif random.random() < 0.9:
            return lose_to_most_common
        else:
            return random.randint(0, 2)