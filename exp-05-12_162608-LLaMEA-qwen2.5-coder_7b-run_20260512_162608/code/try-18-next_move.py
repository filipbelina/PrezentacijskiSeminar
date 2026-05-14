import random
from collections import defaultdict

def next_move(history):
    if not history:
        return random.randint(0, 2)
    
    # Build a 1-step Markov model for my own moves
    markov_model = defaultdict(lambda: [0, 0, 0])
    last_my_move = None
    
    for my_move, _ in history:
        if last_my_move is not None:
            markov_model[last_my_move][my_move] += 1
        last_my_move = my_move
    
    # Calculate the next move based on the Markov model
    next_moves_probs = [sum(markov_model[prev_move]) for prev_move in range(3)]
    if sum(next_moves_probs) == 0:
        return random.randint(0, 2)
    
    next_moves_probs = [p / sum(next_moves_probs) for p in next_moves_probs]
    selected_move = random.choices(range(3), weights=next_moves_probs)[0]
    
    # Add a bit of noise to make the strategy less predictable
    if random.random() < 0.1:
        selected_move = (selected_move + 1) % 3
    
    return selected_move