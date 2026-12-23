# Monty Hall Problem

A small Python experiment comparing switching and staying in a randomized door-choice game.

## How it works

The program runs 10,000 trials, randomly selects a winning door and a player's choice from two doors, and randomly decides whether to switch. It prints the percentage of all trials won by switching and by staying, in that order.

## Run

```bash
python3 Monty_Hall_Problem.py
```

No external packages are required.

## Limitation

This version uses two doors rather than the classic three-door Monty Hall setup. It does not simulate the host revealing a losing door, so its results do not demonstrate the classic 2/3 switching advantage.
