# Robot arm task in Isaac Lab

A simulated robot arm learns to pick up a round part and put it in a hole, with reinforcement learning in NVIDIA Isaac Lab. Then the part is moved a little further each time, to find out where the arm fails.

**Main question:** how does a robot arm learn an assembly task in simulation, and what does it take to build and judge such a task?

## What's here

| Path | What |
|---|---|
| [`PROJECT.md`](PROJECT.md) | Goal, steps, requirements, decisions and sources |
| [`LOG.md`](LOG.md) | What happened, newest on top |
| [`experiments/`](experiments/README.md) | Six small experiments, each with a prediction, a result and an explanation |
| [`setup/`](setup/README.md) | How the machine is set up, and what went wrong |

The arm task gets its own folder once it is built.

## Setup

Runs on a laptop with an RTX 5070 (8 GB). Isaac Lab itself is not in this repo, and neither are training logs and trained models. Small results (CSV files, plots, short videos) are.
