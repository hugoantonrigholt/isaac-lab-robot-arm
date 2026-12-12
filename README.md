# Robot arm task in Isaac Lab

A robot arm task built in NVIDIA Isaac Lab, and an arm trained on it with reinforcement learning. The arm learns in simulation by trying the task many times.

**Main question:** how does a robot arm learn a task in simulation, and what does it take to build and judge such a task?

## What's here

| Path | What |
|---|---|
| [`experiments/`](experiments/README.md) | Six small experiments, each with a prediction, a result and an explanation |

The arm task gets its own folder once it is designed. The first idea is an arm that takes a vial out of a rack.

## Steps

1. Reinforcement learning basics and Cartpole
2. Train a robot arm on an existing task
3. Design and build a new task
4. Train on it and test how well it works

The first two steps follow NVIDIA's course [Getting Started With Isaac Lab](https://docs.nvidia.com/learning/physical-ai/getting-started-with-isaac-lab/latest/index.html).

## Setup

Runs on a laptop with an RTX 5070 (8 GB). Isaac Lab itself is not in this repo, and neither are training logs and trained models. Small results (CSV files, plots, short videos) are.
