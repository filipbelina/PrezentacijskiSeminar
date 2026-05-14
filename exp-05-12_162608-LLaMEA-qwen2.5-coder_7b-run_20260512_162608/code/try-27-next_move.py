import random
from collections import Counter


def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)

    # Initialize Markov chain and frequency counter
    own_moves = [own for (own, opp) in history]
    markov_chain = {i: Counter() for i in range(3)}
    freq_counter = Counter()

    for own, opp in history:
        freq_counter[opp] += 1
        if len(history) > 1:
            prev_own = history[-2][0]
            markov_chain[prev_own][own] += 1

    # Determine most frequent move against opponent
    most_common_opp_move = freq_counter.most_common(1)[0][0]
    beat_most_common_opp_move = (most_common_opp_move - 1) % 3

    # Use Markov chain if possible, otherwise use frequency counter
    if len(history) > 1:
        prev_own_move = history[-1][0]
        next_move_probabilities = markov_chain[prev_own_move]
        if next_move_probabilities:
            predicted_next_move = max(next_move_probabilities, key=next_move_probabilities.get)
            return (predicted_next_move - 1) % 3

    # Otherwise, play the move that beats the opponent's most frequent past move
    return beat_most_common_opp_move
