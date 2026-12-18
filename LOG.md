# Log

One entry after every working session, newest on top.

```
## YYYY-MM-DD · what I worked on
Did:
Saw: (numbers, and links to results)
Decided:
Stuck on:
Next:
```

---

## 2026-12-18 · ready to work without internet
Did: downloaded everything the course's commands need, and tested it with the network off: Cartpole trains and the course's arm runs. Every experiment now has its own folder with the template.
Saw: Isaac Lab keeps the scene files it downloads (ground plane, robots) in `/tmp`, which Ubuntu empties at every boot. Without a fix every run after a reboot downloads them again. The extra for RTX recording, `ovrtx`, is a 2.3 GB download.
Decided: the scene files are kept in `~/.cache/isaaclab-assets`, and a line in `~/.bashrc` links `/tmp/https` to it.
Stuck on: nothing.
Next: Robot Learning Fundamentals 2, then on to experiment 1, prediction first.

## 2026-12-14 · first course lesson
Did: answered the question of Robot Learning Fundamentals 1, about a programmed and a learned robot arm.
Saw: training only changes the numbers inside the policy. The reward, the observations and the actions stay the same. After training the policy is normally fixed, so it only works reliably close to what it practised. That is what moving the part 1 to 5 cm will test.
Decided: nothing new.
Stuck on: nothing.
Next: Robot Learning Fundamentals 2, then experiment 1, prediction first. The Ubuntu installation row in `setup/README.md` is still empty.

## 2026-12-14 · Isaac Lab works, Cartpole trains
Did: installed Isaac Lab 3.0.0 with Newton, without Isaac Sim. Trained Cartpole, watched it in the viewer and tested it separately. Steps, versions and the test script are in [`setup/`](setup/README.md). Downloaded NVIDIA's robot arm project for later.
Saw: 4,096 robots trained in 37 seconds with 355 MiB of GPU memory. Mean reward 4.93. On 256 new starts every pole ended within 0.4° of upright, without any force they all fell. `success_rate` in the log does not check the pole, only that the cart stays on the track.
Decided: what experiments 1 to 3 are, and which course lessons to follow. See [`experiments/`](experiments/README.md) and `PROJECT.md`.
Stuck on: nothing.
Next: fill in how the Ubuntu installation went in `setup/README.md`. The course's Cartpole project is ready, so read the lessons for step 2 and start experiment 1, prediction first.

## 2026-12-14 · Ubuntu installed
Did: installed Ubuntu 24.04 next to Windows. Put the whole plan in `PROJECT.md`.
Decided: the task is fixed. The arm puts a round part in a wide hole, and the part is moved 1 to 5 cm to find where it fails.
Next: NVIDIA driver, Isaac Lab 3.0.0, train Cartpole. Write the steps and problems in `setup/README.md`.
