import random

# Helper function to compute the 1-step transition matrix from history
def compute_transition_matrix(histories):
    # Initialize transition matrices for self and opponent
    self_transitions = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    opp_transitions = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

    # Count transitions in the history
    for hist in histories:
        own_move, opp_move = hist[-1]
        self_transitions[own_move][(own_move - 1) % 3] += 1
        self_transitions[(own_move + 1) % 3][own_move] += 1
        opp_transitions[opp_move][(opp_move - 1) % 3] += 1
        opp_transitions[(opp_move + 1) % 3][opp_move] += 1

    # Normalize the transition matrices to probabilities
    for i in range(3):
        total_self = sum(self_transitions[i])
        total_opp = sum(opp_transitions[i])
        if total_self > 0:
            self_transitions[i] = [x / total_self for x in self_transitions[i]]
        if total_opp > 0:
            opp_transitions[i] = [x / total_opp for x in opp_transitions[i]]

    return self_transitions, opp_transitions

# Function to predict the opponent's next move based on their history
def predict_opponent_move(opp_history, opp_transitions):
    if not opp_history:
        return random.choice([0, 1, 2])  # Uniform distribution if no history
    
    last_opp_move = opp_history[-1][1]
    next_moves_probs = opp_transitions[last_opp_move]
    
    # Select the move with maximum probability
    return max(range(3), key=lambda m: next_moves_probs[m])

# Main function to determine the next move
def next_move(history):
    try:
        if not history:
            return random.choice([0, 1, 2])  # Initial random choice

        own_history = [x[0] for x in history]
        opp_history = [x[1] for x in history]

        self_transitions, opp_transitions = compute_transition_matrix(history)

        predicted_opp_move = predict_opponent_move(opp_history, opp_transitions)
        
        # Predict the move that beats the opponent's most likely next move
        return (predicted_opp_move - 1) % 3
    except Exception as e:
        print(f"Error: {e}")
        return random.choice([0, 1, 2])  # Fallback to random in case of error