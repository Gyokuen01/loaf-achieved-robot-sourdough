# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/Gyokuen01/loaf-achieved-robot-sourdough/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/Gyokuen01/loaf-achieved-robot-sourdough/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

Entry for the make.fun competition
[u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7).

## The picture

One square image, composed to read at a glance:

- A tiny, earnest blue kitchen robot stands centre frame in a
  flour-dusted apron, both segmented arms hoisting a wooden board
  high above its head in a weightlifter's victory pose.
- The sourdough on the board is the punchline: one end balloons
  into a knobbly tower while the scored body sags and leans toward
  the board's edge, forever about to slide off.
- The robot's face carries the charm. One glowing amber eye
  squints with pride, the other stays wide and hopeful, and a
  small satisfied smile says the loaf is perfect because it is
  theirs.
- Flour hangs in the warm window light, dusts the robot's face
  and apron, and spills from a tipped sack on the counter, so the
  lost fight with the flour bag is part of the story.
- The kitchen stays cosy and uncluttered: copper pans, soft
  curtains, and golden light frame the robot without competing
  with the silhouette.

Character charm first, comedic timing second, visual clarity
always: hopeful face, sagging loaf, and proud stance land as one
clear visual joke.

## How it runs

`main.py` uses only the Python standard library. It reads the
committed `entry-asset.jpg`, verifies that it is a whole JPEG of
exactly 1024 by 1024 pixels and at most 1 MiB, then writes those
exact bytes to `entry.png` inside the output directory named by
`MAKEFUN_OUTPUT_DIR`, or `/output` when that variable is unset.

The program is deterministic: no network, no clock, and no
randomness, so repeated runs produce byte-identical output.
