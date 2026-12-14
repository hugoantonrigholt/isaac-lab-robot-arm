"""Tests a trained Cartpole robot on new random starts and prints how far the pole is from upright.

Run it from the IsaacLab folder, after training and `play` (play saves the policy.pt file):
    uv run python PATH/TO/check_cartpole.py PATH/TO/policy.pt
"""

import sys

import gymnasium as gym
import torch

import isaaclab_tasks  # noqa: F401  needed, this makes the cartpole task known to gym
from isaaclab.utils.math import wrap_to_pi
from isaaclab_tasks.utils import parse_env_cfg

TASK = "Isaac-Cartpole-Direct"
ROBOTS = 256
STEPS = 295  # an attempt is 300 steps, stop just before the reset

cfg = parse_env_cfg(TASK, device="cuda:0", num_envs=ROBOTS)
cfg.seed = 7  # not the training seed
env = gym.make(TASK, cfg=cfg)
policy = torch.jit.load(sys.argv[1]).to("cuda:0").eval()


def pole_angles(obs):
    # second number in the observation is the pole angle. wrap, so a full turn counts as 0 again
    return torch.rad2deg(wrap_to_pi(obs["policy"][:, 1]).abs())


for name in ["trained", "no force"]:
    obs, _ = env.reset()
    start = pole_angles(obs)
    off_track = 0
    with torch.inference_mode():
        for _ in range(STEPS):
            if name == "trained":
                action = policy(obs["policy"])
            else:
                action = torch.zeros(ROBOTS, 1, device="cuda:0")
            obs, _, terminated, _, _ = env.step(action)
            off_track += int(terminated.sum())
    end = pole_angles(obs)
    print(
        f"{name}: start mean {start.mean():.1f}, end mean {end.mean():.1f}, "
        f"end largest {end.max():.1f} degrees, {off_track} off the track"
    )

env.close()
