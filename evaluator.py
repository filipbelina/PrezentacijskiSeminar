from __future__ import annotations

import json
import random
import statistics
import time
import traceback
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from opponents import MOVES, OPPONENTS, beats

N_MATCHES_PER_OPP   = 5
N_ROUNDS_PER_MATCH  = 100
EVAL_SEED_BASE      = 1234
ROUND_TIMEOUT_SECS  = 0.05


def play_match(
    strategy: Callable,
    opponent_fn: Callable,
    n_rounds: int = N_ROUNDS_PER_MATCH,
    seed: Optional[int] = None,
) -> float:
    rng_p = random.Random(seed)
    rng_o = random.Random(None if seed is None else seed + 1)
    history_p: List[Tuple[int, int]] = []
    history_o: List[Tuple[int, int]] = []
    score = 0

    for _ in range(n_rounds):
        try:
            t0 = time.perf_counter()
            p_move = strategy(list(history_p))
            elapsed = time.perf_counter() - t0
            if elapsed > ROUND_TIMEOUT_SECS:
                pass
            if not isinstance(p_move, int) or p_move not in MOVES:
                p_move = rng_p.choice(list(MOVES))
                score -= 1
                history_p.append((p_move, -1))
                history_o.append((-1, p_move))
                continue
        except Exception:
            score -= 1
            continue

        o_move = opponent_fn(list(history_o), rng_o)
        if not isinstance(o_move, int) or o_move not in MOVES:
            o_move = rng_o.choice(list(MOVES))

        if beats(p_move, o_move):
            score += 1
        elif beats(o_move, p_move):
            score -= 1

        history_p.append((p_move, o_move))
        history_o.append((o_move, p_move))

    return score / n_rounds

_SAFE_BUILTINS = {
    "len": len, "range": range, "min": min, "max": max, "sum": sum,
    "abs": abs, "round": round, "int": int, "float": float, "bool": bool,
    "str": str, "list": list, "tuple": tuple, "dict": dict, "set": set,
    "frozenset": frozenset,
    "enumerate": enumerate, "zip": zip, "map": map, "filter": filter,
    "sorted": sorted, "reversed": reversed, "any": any, "all": all,
    "True": True, "False": False, "None": None,
    "isinstance": isinstance, "type": type,
    "__import__": __import__,
    "Exception": Exception, "ValueError": ValueError, "TypeError": TypeError,
    "IndexError": IndexError, "KeyError": KeyError,
    "print": print,
}


def compile_strategy(code: str) -> Callable:
    namespace: Dict[str, object] = {"__builtins__": _SAFE_BUILTINS}
    exec(code, namespace)
    fn = namespace.get("next_move")
    if fn is None or not callable(fn):
        raise ValueError("Strategy code must define a callable `next_move(history)`.")
    return fn


_eval_hook: Optional[Callable[[dict], None]] = None


def set_eval_hook(fn: Optional[Callable[[dict], None]]) -> None:
    global _eval_hook
    _eval_hook = fn


def evaluate_solution(solution, explogger=None):
    code = getattr(solution, "code", "")
    name = getattr(solution, "name", "anonymous") or "anonymous"
    error_obj: Optional[Exception] = None
    per_opp_means: Dict[str, float] = {}

    try:
        strategy = compile_strategy(code)
    except Exception as e:
        error_obj = e
        tb = traceback.format_exc(limit=3)
        feedback = (
            f"Strategy failed to compile.\n{tb}\n"
            "Please return a valid `next_move(history)` function."
        )
        solution.set_scores(-1.5, feedback, error=error_obj)
        if _eval_hook:
            _eval_hook({
                "name": name, "fitness": -1.5, "code": code,
                "per_opp": {}, "error": f"{type(e).__name__}: {e}",
            })
        return solution

    per_opp_scores: Dict[str, List[float]] = {}
    for opp_name, opp_fn in OPPONENTS.items():
        scores: List[float] = []
        for m_idx in range(N_MATCHES_PER_OPP):
            seed = EVAL_SEED_BASE + (hash((opp_name, m_idx)) & 0xFFFF)
            try:
                s = play_match(strategy, opp_fn, N_ROUNDS_PER_MATCH, seed=seed)
            except Exception as e:
                error_obj = e
                s = -1.0
            scores.append(s)
        per_opp_scores[opp_name] = scores
        per_opp_means[opp_name] = statistics.mean(scores)

    overall = statistics.mean(per_opp_means.values())

    lines = ["Per-opponent mean score (range -1 worst .. +1 best):"]
    for k, v in per_opp_means.items():
        bar = _ascii_bar(v)
        lines.append(f"  {k:>20s}: {v:+.3f}  {bar}")
    lines.append(f"  {'OVERALL':>20s}: {overall:+.3f}")
    lines.append("")
    lines.append(
        "Reminder: ROCK=0 beats SCISSORS=1, SCISSORS=1 beats PAPER=2, "
        "PAPER=2 beats ROCK=0. The move that beats m is (m-1)%3."
    )
    lines.append(
        "Try to improve weak match-ups (low/negative scores) without "
        "losing ground on strong ones. Remember the uniform_random opponent "
        "is at the Nash equilibrium and any score above 0 against it is a "
        "statistical artefact, not exploitable structure."
    )
    feedback = "\n".join(lines)

    solution.set_scores(overall, feedback, error=error_obj)

    if _eval_hook:
        _eval_hook({
            "name": name,
            "fitness": overall,
            "code": code,
            "per_opp": dict(per_opp_means),
            "error": (f"{type(error_obj).__name__}: {error_obj}"
                      if error_obj else None),
        })
    return solution


def _ascii_bar(v: float, width: int = 20) -> str:
    v = max(-1.0, min(1.0, v))
    half = width // 2
    if v >= 0:
        n = int(round(v * half))
        return "·" * half + "|" + "█" * n + " " * (half - n)
    else:
        n = int(round(-v * half))
        return " " * (half - n) + "█" * n + "|" + "·" * half
