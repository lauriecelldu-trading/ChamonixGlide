# Chamonix Glide

A 3D skiing game that runs in the browser. Ski from a summit above the clouds down to a glowing Alpine village, using the arrow keys or your own body through the camera.

**[Play it here](https://claude.ai/artifact/2QQ8TkHVthqfAWNvHBcUuc)**

![A skier leaping over an Alpine village at dusk](images/cover.jpg)

Created and directed by **Lauriecell Du**. Built with **Claude, by Anthropic**. Christmas 2026.

Chamonix Glide is a skiing remix of **Snowbody**, a snowboarding game that was made with Claude.

## How to play

- **Keyboard:** arrow keys to steer
- **Camera:** face the screen, lean or turn to steer, hop to jump. The game says no video is ever sent.

## What this version adds

- A skier with two skis and poles, in place of the snowboarder
- Body controls for skiers: lean, turn and hop, with her chest, lean and arms copying the player
- Polar bears, igloos, extra reindeer, glaciers and five ice arches
- Costume skiers: a T-rex, a Yeti, a penguin and a flamingo
- Falling snow, new music, richer colours and a new cover

![A costume skier on the run](images/costume-skiers.jpg)
![Skiing towards an ice arch](images/ice-arch.jpg)

## What is in this project

| Folder | What it holds |
|---|---|
| `src` | The code added to the game, and the script that applies it |
| `art-tools` | Scripts that made the characters, the ice positions, the recoloured outfit and the cover |
| `data` | The finished characters and positions |
| `skills/flow-game-builder` | A Claude skill for building movement games, written from what this project taught us |
| `skills/game-look-and-feel` | A Claude skill for how a game looks, sounds, moves and guides the player |
| `docs/what-i-learned.md` | Lessons from the project |

### The original game is not included

This project holds only the work added for Chamonix Glide. Snowbody's own code, models and textures are left out because they are not ours to republish. **It will not run on its own.** To play, use the link above.

If you have your own copy of the original, put it in a folder called `original`, make a folder called `dist` containing the game's files, and run `python3 src/build.py` from the top folder. The patches expect the exact version they were written for. The art tools also need some working files that are not included.

## Using the skills

Upload either `SKILL.md` file to Claude as a skill. Use both together for the best result:

- **`flow-game-builder`** covers how the game moves: physics, controls, body tracking and world building.
- **`game-look-and-feel`** covers colour, light, animation, camera, sound, music, tips and covers. It includes a small tested starter kit.

Then ask for a movement game such as surfing, skating or skiing.

## Copy it and make it yours

Please do. Copy the code, the characters and the skills, change them, and build your own game on top. The work added for Chamonix Glide is shared under the [MIT licence](LICENSE), so all we ask is that you keep the licence note.

The licence covers our work only. It does not cover Snowbody or the other tools below, and the pictures in `images` show Snowbody's artwork too.

Easiest way to start: give Claude the skills, then say what you want to build. For example: "Make me an endless surfing game. I steer by leaning."

## Credits

The mountain, the village, the rider and most of the sounds come from Snowbody. The game also uses three.js, Google's MediaPipe pose models, the Jost typeface and FXAA. Full credits and licences are on the Credits page inside the game.
