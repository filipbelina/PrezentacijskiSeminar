from __future__ import annotations

import random
from collections import Counter
from typing import Callable, Dict, List, Tuple

ROCK, SCISSORS, PAPER = 0, 1, 2
MOVES: Tuple[int, int, int] = (ROCK, SCISSORS, PAPER)
NAMES: Dict[int, str] = {ROCK: "ROCK", SCISSORS: "SCISSORS", PAPER: "PAPER"}

History = List[Tuple[int, int]]
OpponentFn = Callable[[History, random.Random], int]


def beats(a: int, b: int) -> bool:
    return (b - a) % 3 == 1


def winning_move_against(m: int) -> int:
    return (m - 1) % 3

def uniform_random(history: History, rng: random.Random) -> int:
    return rng.choice(MOVES)


def always_rock(history: History, rng: random.Random) -> int:
    return ROCK


def biased_paper(history: History, rng: random.Random) -> int:
    r = rng.random()
    if r < 0.6:
        return PAPER
    if r < 0.8:
        return ROCK
    return SCISSORS


def copycat(history: History, rng: random.Random) -> int:
    if not history:
        return rng.choice(MOVES)
    return history[-1][1]


def frequency_counter(history: History, rng: random.Random) -> int:
    if not history:
        return rng.choice(MOVES)
    opp_moves = [opp for (_, opp) in history]
    most_common = Counter(opp_moves).most_common(1)[0][0]
    return winning_move_against(most_common)


def markov_1(history: History, rng: random.Random) -> int:
    if len(history) < 2:
        return rng.choice(MOVES)
    transitions: Counter = Counter()
    for i in range(len(history) - 1):
        prev = history[i][1]
        nxt = history[i + 1][1]
        transitions[(prev, nxt)] += 1
    last_opp = history[-1][1]
    candidates = {nxt: c for (p, nxt), c in transitions.items() if p == last_opp}
    if not candidates:
        return rng.choice(MOVES)
    pred = max(candidates, key=candidates.get)
    return winning_move_against(pred)


OPPONENTS: Dict[str, OpponentFn] = {
    "uniform_random":     uniform_random,
    "always_rock":        always_rock,
    "biased_paper":       biased_paper,
    "copycat":            copycat,
    "frequency_counter":  frequency_counter,
    "markov_1":           markov_1,
}
