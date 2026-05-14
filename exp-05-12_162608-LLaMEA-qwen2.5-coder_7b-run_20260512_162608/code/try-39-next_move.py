import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    move_counts = Counter(opp_moves)
    most_common = move_counts.most_common(1)[0][0]
    second_most_common = move_counts.most_common(2)[1][0] if len(move_counts) > 1 else -1
    
    # The move that beats m is (m - 1) % 3 in our encoding.
    beat_most_common = (most_common - 1) % 3
    beat_second_most_common = (second_most_common - 1) % 3 if second_most_common != -1 else None
    
    # Bias towards the move that beats the most common opponent's move, unless it leads to a predictable pattern.
    if len(history) < 5 or random.random() < 0.8:
        return beat_most_common
    elif beat_second_most_common is not None and random.random() < 0.2:
        return beat_second_most_common
    else:
        # Add some randomness to avoid predictability.
        return (beat_most_common + random.randint(-1, 1)) % 3