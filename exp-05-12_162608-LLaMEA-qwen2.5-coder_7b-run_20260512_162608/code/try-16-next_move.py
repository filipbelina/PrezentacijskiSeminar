import random
from collections import defaultdict

def next_move(history):
    # Initialize Markov chains for each state
    if len(history) < 3:
        return random.randint(0, 2)
    
    markov_1 = defaultdict(lambda: [1/3]*3)
    markov_2 = defaultdict(lambda: [1/3]*3)
    
    for (own_move, opp_move), (_, prev_opp_move) in zip(history[1:], history):
        markov_1[(own_move, prev_opp_move)][opp_move] += 1
        markov_2[(own_move, prev_opp_move)][opp_move] += 1
    
    # Normalize the counts to probabilities
    for state, transitions in markov_1.items():
        total = sum(transitions)
        markov_1[state] = [t / total for t in transitions]
    
    for state, transitions in markov_2.items():
        total = sum(transitions)
        markov_2[state] = [t / total for t in transitions]
    
    # Predict the opponent's next move using both chains
    prev_two_moves = history[-2:]
    if len(prev_two_moves) == 1:
        prev_move, _ = prev_two_moves[0]
        pred_opp_move = random.choices(range(3), markov_1[(prev_move, -1)])[0]
    else:
        prev_move, prev_prev_move = prev_two_moves
        pred_opp_move = random.choices(range(3), markov_2[(prev_move, prev_prev_move)])[0]
    
    # Choose the move that beats the predicted opponent's move
    return (pred_opp_move - 1) % 3