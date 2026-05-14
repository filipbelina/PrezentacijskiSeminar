import random
from collections import Counter


def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_own, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    
    # The move that beats m is (m - 1) % 3 in our encoding.
    beat_move = (most_common - 1) % 3
    
    # Introduce slight bias to counteract copycat strategies
    if len(history) >= 5:
        last_two_moves = [move for _, move in history[-2:]]
        if most_common == last_two_moves[0] and last_two_moves[0] == last_two_moves[1]:
            beat_move = (most_common + 1) % 3
    
    # Add randomness to avoid predictable behavior
    return (beat_move + random.randint(-1, 1)) % 3