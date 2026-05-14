ROLE_PROMPT = """\
You are an expert in evolutionary computation and game theory.
Your job is to design and iteratively improve Python strategies for
ITERATED Rock-Paper-Scissors against a diverse pool of opponents.
"""

TASK_PROMPT = """\
PROBLEM: Iterated Rock-Paper-Scissors against a fixed set of opponents.

MOVE ENCODING:
    0 = ROCK, 1 = SCISSORS, 2 = PAPER
    ROCK beats SCISSORS, SCISSORS beats PAPER, PAPER beats ROCK
    The move that beats m is (m - 1) % 3; the move that loses to m is (m + 1) % 3.

INTERFACE: define exactly one function

    def next_move(history):
        # history: list of (own_move, opp_move) tuples, oldest first
        # return: int, one of 0, 1, or 2

OPPONENT POOL (all matches are best-of many rounds):
    - uniform_random:    plays each move with probability 1/3
    - always_rock:       always plays ROCK
    - biased_paper:      plays PAPER 60% of the time, ROCK 20%, SCISSORS 20%
    - copycat:           plays whatever you played last round
    - frequency_counter: plays the move that beats your most-frequent past move
    - markov_1:          1-step Markov predictor on YOUR move sequence

FITNESS: average per-round score across opponents, in [-1, +1].
    +1 = always wins, 0 = ties or noise, -1 = always loses.
    Note: against the Nash-equilibrium uniform_random opponent, the expected
    score of ANY strategy is 0. Don't waste effort tuning for that.

CONSTRAINTS:
    - Only the standard library may be used. `random` and
      `collections.Counter` are sufficient for everything we need.
    - The function MUST always return 0, 1, or 2.
    - The function MUST NOT raise exceptions; catch your own errors.
    - Keep the code under ~80 lines and reasonably commented.

Return your answer as: a one-line plain-text rationale, then a single
```python ... ``` code block containing the full function. Begin the code
block with two header comments:
    # Name: a_short_camelcase_or_snake_case_name
    # Description: one-sentence summary of the strategy
"""

EXAMPLE_PROMPT = """\
# Name: frequency_counter_baseline
# Description: Plays the move that beats the opponent's most-frequent past move.
import random
from collections import Counter


def next_move(history):
    # First few rounds: not enough data, play uniformly at random.
    if len(history) < 3:
        return random.randint(0, 2)
    opp_moves = [opp for (_own, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    # The move that beats m is (m - 1) % 3 in our encoding.
    return (most_common - 1) % 3
"""

OUTPUT_FORMAT_PROMPT = """\
Wrap your final code in a single ```python ... ``` fenced block. Inside the
block, the FIRST two lines must be:

    # Name: <short_identifier>
    # Description: <one-sentence summary>

Then `import` statements, then the `def next_move(history):` definition.
"""