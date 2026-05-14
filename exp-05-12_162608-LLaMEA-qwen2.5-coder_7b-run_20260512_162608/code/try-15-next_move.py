import random

def next_move(history):
    if not history:
        return random.choice([0, 1, 2])
    
    # Count the opponent's moves
    opp_moves = [opp_move for _, opp_move in history]
    most_frequent_opp_move = max(set(opp_moves), key=opp_moves.count)
    
    # Markov predictor on own move sequence
    my_last_move = history[-1][0] if history else None
    
    if my_last_move is not None:
        markov_move = (my_last_move + 1) % 3
    else:
        markov_move = random.choice([0, 1, 2])
    
    # Combine the two strategies with a slight bias to avoid repeating moves too frequently
    move_probabilities = [0.5, 0.3, 0.2]
    
    if markov_move == most_frequent_opp_move:
        move_probabilities[markov_move] += 0.1
    
    next_move = random.choices([0, 1, 2], weights=move_probabilities)[0]
    
    return next_move