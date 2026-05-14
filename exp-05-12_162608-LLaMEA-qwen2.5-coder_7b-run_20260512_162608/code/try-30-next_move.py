import random
from collections import Counter

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    
    # Determine the move that beats the opponent's most frequent move.
    beat_move = (most_common - 1) % 3
    
    # Add randomness to counter weak opponents, but still aim to beat their most common move.
    if len(history) < 5:
        return random.choice([beat_move, (beat_move + 1) % 3, (beat_move + 2) % 3])
    
    # For longer histories, slightly bias towards beating the opponent's most frequent move but with more randomness.
    bias_factor = min(0.6, len(history) / 100)
    biased_choice = random.choices([beat_move, (beat_move + 1) % 3, (beat_move + 2) % 3], weights=[bias_factor, 0.5 * (1 - bias_factor), 0.5 * (1 - bias_factor)], k=1)[0]
    
    return biased_choice