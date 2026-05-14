import random
from collections import defaultdict

def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    
    # Create Markov chains for both my and opponent's move sequences
    my_chain = defaultdict(lambda: [0, 0, 0])
    opp_chain = defaultdict(lambda: [0, 0, 0])
    
    for (own_move, opp_move) in history:
        my_chain[own_move][opp_move] += 1
        opp_chain[opp_move][own_move] += 1
    
    # Normalize the chains
    for move, counts in my_chain.items():
        total = sum(counts)
        my_chain[move] = [c / total if total else 0.333 for c in counts]
    
    for move, counts in opp_chain.items():
        total = sum(counts)
        opp_chain[move] = [c / total if total else 0.333 for c in counts]
    
    # Predict the opponent's next move based on my past moves
    own_moves = [own for (own, _opp) in history]
    most_common_opp_move = max(set(own_moves), key=own_moves.count)
    predicted_opp_move = opp_chain[most_common_opp_move].index(max(opp_chain[most_common_opp_move]))
    
    # Choose the move that beats the predicted opponent's move
    return (predicted_opp_move - 1) % 3