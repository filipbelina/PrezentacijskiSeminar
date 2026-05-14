import random
from collections import Counter


def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    
    # The move that beats m is (m - 1) % 3.
    beat_most_common = (most_common - 1) % 3
    
    # Adapt against copycat strategies: with probability 0.2, choose the move that beats the last few rounds' moves.
    recent_moves = [opp for _, opp in history[-5:]]
    if len(recent_moves) > 0:
        recent_most_common = Counter(recent_moves).most_common(1)[0][0]
        beat_recent_most_common = (recent_most_common - 1) % 3
        return beat_recent_most_common if random.random() < 0.2 else beat_most_common
    
    # Slight bias towards copying the last few rounds to avoid losing to simple copycat strategies.
    if len(history) >= 5:
        last_two_moves = [opp for _, opp in history[-2:]]
        if len(last_two_moves) == 2 and last_two_moves[0] == last_two_moves[1]:
            return (last_two_moves[0] - 1) % 3
    
    return beat_most_common