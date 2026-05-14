# LLM-upravljana evolucijska optimizacija heuristika na primjeru igre Kamen-Škare-Papir

Seminarski rad, FER, ak. god. 2025./2026.
Autor: Filip Belina

## Sažetak

Implementacija LLaMEA okvira (van Stein i Bäck, 2024) na iteriranoj igri Kamen-Škare-Papir. Lokalni jezični model qwen2.5-coder:7b poslužen preko Ollame koristi se kao operator varijacije unutar (mu + lambda) evolucijske petlje. Populaciju čine Python funkcije s potpisom `next_move(history) -> int`. Strategije se ocjenjuju protiv fiksnog skupa od šest protivnika, a cilj je iskoristiti njihove slabosti ondje gdje to dopušta struktura, te se približavati uniformnoj strategiji protiv onih koji nas pokušavaju modelirati.

## Postavke

Evolucijska petlja je (mu + lambda) s elitizmom, mu iz skupa {5, 10}, pet generacija po izvođenju. Sistemski prompt za LLM sadrži opis problema, kodiranje poteza, opis skupa protivnika i feedback po protivniku za najbolje kandidate iz prethodne generacije. LLM vraća funkciju u Python kodu, koja se zatim sandboxira i pokreće protiv pool-a.

Protivnici: uniform_random, always_rock, biased_paper, copycat, frequency_counter, markov_1.

Fitness je prosjek per-round skora po protivniku, u rasponu od minus jedan do plus jedan.

Provedeno je pet neovisnih izvođenja. Za svako je sačuvan log populacije (log\*.jsonl) i transkript komunikacije s LLM-om (conversationlog\*.jsonl).

## Tehnologije

- Python 3.11 ili noviji
- Ollama za lokalno posluživanje LLM-a
- model qwen2.5-coder:7b, oko 4,7 GB, radi i na CPU-u
- za same strategije samo standardna biblioteka

## Pokretanje

```bash
# Instalacija Ollame i modela
curl -fsSL https://ollama.com/install.sh | sh
ollama pull qwen2.5-coder:7b
ollama serve &

# Klon i instalacija
git clone <REPOZITORIJ-URL>
cd llamea-rps
pip install -r requirements.txt

# Pokretanje evolucije
python run_evolution.py --pop 5 --generations 5 --log log.jsonl

# Evaluacija pojedinačne strategije
python evaluator.py --strategy strategies/best_run3.py --rounds 500 --repeat 5
```

## Struktura repozitorija

```
/
├── run_evolution.py    glavna evolucijska petlja
├── evaluator.py        samostalna evaluacija strategije protiv pool-a
├── opponents.py        implementacije šest protivnika
├── prompts.py          sistemski prompt za LLM
```

## Repozitorij

https://github.com/filipbelina/PrezentacijskiSeminar.git

## Rezultati

| Izvođenje | mu | Najbolji fitness | Generacija s najboljom jedinkom | Klasa strategije |
|-----------|----|------------------|------------|------------------|
| Run 1 | 10 | 0,201 | 5 | frequency-counter sa recency šumom |
| Run 2 | 5  | 0,366 | 0 | Markov, my_move predicts opp_move |
| Run 3 | 5  | 0,392 | 5 | Markov dubine 2 s malom stohastičkom eksploracijom |
| Run 4 | 5  | 0,301 | 1 | Markov, opp_move predicts own_move |
| Run 5 | 10 | 0,234 | 3 | Markov, my_move predicts opp_move, s lookaheadom |

Najbolji evoluirani kandidat dolazi iz Runa 3 (mu = 5, peta generacija) i postiže fitness 0,392. Strategija je Markovljev prediktor dubine 2 koji za stanje uzima par (my_last, opp_last) i u 10 posto slučajeva radi nasumični pomak da bi razbio predvidljivost protiv markov_1 protivnika.

## Literatura

1. van Stein, N., Bäck, T. LLaMEA: A Large Language Model Evolutionary Algorithm for Automatically Generating Metaheuristics. IEEE TEC, 2024.
2. Liu, F. et al. Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model. ICML, 2024.
3. Nash, J. F. Equilibrium Points in N-Person Games. PNAS, 1950.
