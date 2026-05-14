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
    
    # Determine if we should play the beat move based on recent performance
    recent_opp_moves = [opp_move for _, opp_move in history[-5:]]
    recent_score = sum((1 if move == beat_most_freq else -1) for move, _ in zip(recent_opp_moves, recent_opp_moves[1:]))
    
    # Adjust the probability of playing the beat move based on recent score
    prob_beat = 0.8 + (recent_score / len(recent_opp_moves)) * 0.2
    
    if random.random() < prob_beat:
        return beat_most_freq
    else:
        return random.choice([0, 1, 2])