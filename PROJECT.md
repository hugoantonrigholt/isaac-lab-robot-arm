# The project

Everything you need to know to work on this. What happened lately is in [LOG.md](LOG.md).

## Goal

A simulated robot arm learns to pick up a round part and put it in a wide hole. Then the part is moved a little further from its normal place each time, to find out where the arm fails.

**Main question:** how does a robot arm learn an assembly task in simulation, and what does it take to build and judge such a task?

**Test question:** how far can the part be moved before the trained arm can no longer put it in the hole?

It is about the principle of assembly, not one product. The point is to understand it: explain what each part of the reward does, and know when the arm fails and why.

## Steps

Each step answers a question that the next one needs.

| Step | Question | Done when |
|---|---|---|
| 1. A working environment | Can someone else repeat this setup? | Cartpole trains on Ubuntu and the steps are in `setup/` |
| 2. The learning loop | What happens when one thing changes? | Experiments 1 to 3, on Cartpole |
| 3. The arm moves | How many robots fit on this laptop? | Experiment 4, with the arm from NVIDIA's course |
| 4. The reward | What does one part of the reward teach? | Experiment 5, and the targets below are filled in |
| 5. Pick up and hold | Can the arm hold the part above the hole? | Own scene and test work, and the arm holds the part |
| 6. Put it in and find the limit | How far can the part be moved? | Experiment 6: three trainings, six distances |

### What to follow from the course

| Step | Lessons | Why |
|---|---|---|
| 2 | Robot Learning Fundamentals 1 to 9, then Isaac Lab Basics 1 to 7 | What a reward is and how to judge a trained robot, before training one |
| 3 | Train a Robot Arm 1 to 4 | Build the scene with the arm, the vial and the rack |
| 4 | Train a Robot Arm 5, and 7 about repeating experiments. Read Train a Microduck 7 | Train the arm. The Microduck lesson shows what happens when one part of the reward is left out |
| 5 and 6 | None | The own task |

Not needed: Train a Robot Arm 6, because it uses a camera, and building the Microduck.

In step 5 the test is made first, then the part and the hole, then the training.

If the own part and hole do not work in the simulation, the fallback is the vial and rack from the course, with one chosen opening.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The arm picks up one round part and puts it in one hole, in simulation | Must |
| FR-02 | The task checks by itself if an attempt succeeded: all the way in, upright, not moving, gripper open | Must |
| FR-03 | The reward is made of separate parts that are logged one by one | Must |
| FR-04 | A test runs the trained robot on fixed start positions | Must |
| FR-05 | The test moves the part away from its normal place in fixed steps | Must |
| FR-06 | Isaac Lab trains Cartpole on Ubuntu | Must |
| FR-07 | A programmed arm does the same test. Dropped first | Should |
| FR-08 | The test also turns the part | Could |
| FR-09 | The test also changes the weight and the grip | Could |
| FR-10 | Camera images, a real arm, a tight hole, taking the part out | Won't |

## How it is judged

Targets are set after experiment 5 and before the own task is trained. A target chosen after the result is not a target.

| ID | Criterion | Measured by | Target |
|---|---|---|---|
| QC-01 | Reliable | Successful attempts out of 100, part in its normal place | open |
| QC-02 | Repeatable | QC-01 for three trainings with a different seed | open |
| QC-03 | Better than no training | QC-01 against an untrained robot | Clearly higher every time |
| QC-04 | Fits the laptop | Time for one training | One night at most |
| QC-05 | Explainable | Every part of the reward can be explained | All parts |
| QC-06 | Robust | QC-01 with the part 1, 2, 3, 4 and 5 cm away | open |

## Decisions

| Decision | Why |
|---|---|
| Round part, wide hole | Round works the same from every side, so the arm only learns where the part is. That makes a failure easier to explain |
| Test first, then the reward, then the training | Without a test you can trust, a training number means nothing |
| Basics before the own task | You can't write a good reward before you have seen what one does |
| Simulation only, no camera | Smaller, so every part can be understood |
| Newton instead of full Isaac Sim | Isaac Sim asks for 16 GB of GPU memory, this laptop has 8 |
| Ubuntu 24.04 | The course is written for it. Isaac Sim 6.2 does not list 26.04 |

## Lesson from an earlier run

In November 2026 NVIDIA's peg task trained for 19.4 hours with 32 robots. Two numbers in the same log did not agree:

| In the log | Value | What it meant |
|---|---|---|
| Share of finished attempts that ended in success | 0.87 | Short, easy attempts are counted too often |
| Success rate per start position | 0.14 | The fairer number |
| Success when starting with the peg in the air | 0.00 | The real task was not learned |
| Attempts that started partly in the hole | 97% | It mostly practised the easy start |

So always test a trained robot separately, on fixed starts, and watch videos of the attempts.

## The two course tasks

| | Cartpole | Robot arm (SO-101) |
|---|---|---|
| Goal | Keep a pole upright on a moving cart | Pick up a vial and put it upright in a rack |
| Observation | 4 numbers | 60 numbers, such as joints, gripper and vial |
| Action | 1: push left or right | 6: five joints and the gripper |
| Reward | For staying up, with small penalties | For getting closer, for each step reached, large one for success |
| Attempt ends | After 5 seconds, or cart too far | Success, vial dropped or lost, or after 20 seconds |

The course trains the arm with 4,096 robots at once. How many fit on 8 GB is experiment 4.

## Risks

| Risk | What to do |
|---|---|
| Training takes too long | Time one full training of the arm in step 4, make the task smaller if needed. Experiment 6 needs three trainings |
| The robot finds a trick that gives reward without doing the task | Watch videos, test success separately |
| The arm never finds the hole by itself, because there are no saved start positions for an own part | Teach it in steps: pick up and hold first, then put it in. Idea, not tested: make the part the same size as the vial and put the hole where a rack hole is, so the saved start positions of the course may still work |
| The part moves less in the final test than it already did in training. In the course the vial starts anywhere in an area of about 5 by 8 cm | Fix one exact place as 0 cm and keep the training starts close to it, before building the test |
| The course's own test needs 1,024 robots at once | Check in experiment 4 if that fits on 8 GB |

## Sources

- [Getting Started With Isaac Lab](https://docs.nvidia.com/learning/physical-ai/getting-started-with-isaac-lab/latest/index.html), NVIDIA's course. Steps 1 to 4 follow it
- [Isaac Lab 3.0.0 installation](https://isaac-sim.github.io/IsaacLab/v3.0.0/source/isaaclab/installation.html)
- [IndustReal](https://arxiv.org/abs/2305.17110), Tang et al., 2023. Closest to this task: assembly split into pick, place and insert
- [Factory](https://arxiv.org/abs/2205.03532), Narang et al., 2022. Why assembly is hard for robots
- [Curriculum learning](https://arxiv.org/abs/2003.04960), Narvekar et al., 2020. Start simple, make it harder step by step
- [Deep reinforcement learning that matters](https://arxiv.org/abs/1709.06560), Henderson et al., 2018. Another seed can give a very different result
