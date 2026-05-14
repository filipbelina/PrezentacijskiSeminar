import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    beat_most_common = (most_common - 1) % 3
    
    # Slight bias to avoid losing to simple copycat strategies
    if len(history) >= 5:
        recent_opp_moves = [opp for (_, opp) in history[-5:]]
        if most_common == Counter(recent_opp_moves).most_common(1)[0][0]:
            beat_most_common = (beat_most_common - 1) % 3
    
    # Add randomness to make it harder for opponents to predict
    return random.choice([beat_most_common, (beat_most_common + 1) % 3, (beat_most_common - 1) % 3])