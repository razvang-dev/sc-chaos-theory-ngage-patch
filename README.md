# Splinter Cell Chaos Theory (N-Gage): retail 1.0.240 with debug keys and everything unlocked

**Developed by RazvanG** · [github.com/razvang-dev](https://github.com/razvang-dev)

A patch for the N-Gage version of Tom Clancy's Splinter Cell Chaos Theory. It takes the retail release and adds:

- the debug features of the 1.0.72 press build put back in
- one more cheat that was hidden in the retail code
- the hidden Extras menu open: all 9 outfits and Full Equipment
- all 10 missions open

It loads as fast as the untouched retail version.

**This repository does not contain the game.** You need your own copy of retail version 1.0.240. Only one of its files is changed: `system/apps/6r73/6r73.app`. See [Installing](#installing).

## Contents

1. [Quick start](#quick-start)
2. [All key combinations](#all-key-combinations)
3. [The overlay, line by line](#the-overlay-line-by-line)
4. [Each feature in detail](#each-feature-in-detail)
5. [Extras: outfits and Full Equipment](#extras-outfits-and-full-equipment)
6. [Missions](#missions)
7. [The secret key combination in the original game](#the-secret-key-combination-in-the-original-game)
8. [N-Gage Arena content](#n-gage-arena-content)
9. [Installing](#installing)
10. [What was found](#what-was-found)
11. [What was changed](#what-was-changed)
12. [Differences from the press build](#differences-from-the-press-build)
13. [What was tested](#what-was-tested)
14. [Known limits](#known-limits)
15. [Using the patch script](#using-the-patch-script)
16. [Technical reference](#technical-reference)
17. [Credits](#credits)

## Quick start

1. Hold **C** (the clear key).
2. Tap a number.
3. Release both.

The game stands still while C is held. The change shows once C is released.

To see everything at once, start a mission and do C+1. The debug overlay appears in the top left corner.

The outfits are under **Options > Extras**. All missions are under **Single-Player > Missions**. Both are open from the first start; there is nothing to enter.

## All key combinations

| Keys | Feature | Shown on screen | Source |
|---|---|---|---|
| **C+1** | Cycles the overlay | see below | Press build |
| **C+2** | SkipUpdate: freezes the game, keeps drawing | `SkipUpdate` | Press build |
| **C+3** | Nothing | nothing | Has no visible effect in the press build either |
| **C+4** | Invisibility | `Invisibility On` | Press build |
| **C+5** | Invincibility | `Invincibility On` | Press build |
| **C+6** | Full equipment | `Full Equipment` | Press build |
| **C+7** | Open all doors | `Open all doors` | Press build |
| **C+8** | No mission fail | `No mission fail` | Hidden in retail, not in the press build |

C+9, C+0, C+* and C+# do nothing.

Every feature is a switch: the same keys turn it off again. The game's font has only capitals, so the text appears in upper case.

These C-key switches are off when the game starts. They stay as they are when you quit a mission or start another one. Closing the game turns them all off. The choices in the Extras menu are separate and are kept.

## The overlay, line by line

C+1 steps through three modes, in this order:

1. **Cheat list only.** This is the mode at start. With nothing switched on, nothing is shown.
2. **Full statistics**, with the cheat list below them.
3. **Off.** Switches that are on keep working, but are not listed.

| Line | Meaning |
|---|---|
| `1.0.240` | Version of the game |
| `FPSDraw` | Pictures drawn in the last second |
| `FPSUpdate` | Steps of game logic in the last second. The game aims for about 20 |
| `cam` | Position of the camera: X, Y, Z |
| `pos` | Position of the player: X, Y, Z. Y is the height |
| `rot` | Rotation of the player around X, Y, Z. The second number changes as you turn |
| `Perf chars` | Characters drawn in this picture |
| `rooms` | Rooms drawn in this picture |
| `quads` | Four-sided surfaces drawn in this picture |
| `obj` | Objects drawn in this picture |

`cam`, `pos`, `rot` and the `Perf` lines appear only inside a mission. In the menus you see just the version and the two FPS lines.

The overlay covers part of the pause menu. Do C+1 until it is gone if you need to read what is under it.

## Each feature in detail

**SkipUpdate (C+2).** Game logic stops, the picture is still drawn and the overlay stays live. Movement keys have no effect until you switch it off. Useful for screenshots and for reading values.

**Invisibility (C+4).** The game checks this switch in two places. Both match the places in the press build.

**Invincibility (C+5).** The game checks this switch in the code that handles damage to a character.

**Full equipment (C+6).** Gives you the equipment. The ammunition display in the corner goes from 0 to 88, and back to 0 when it is switched off.

**Open all doors (C+7).** Doors can be opened whatever their lock says. They do not open by themselves: walk up and use key 7 as usual.

**No mission fail (C+8).** The game ignores every event that would end the mission as failed, including death. It does not protect you from damage or bring you back to life. If you only want to survive, use C+5. If you are killed with C+8 on, the usual failure screen does not come, and you may have to quit the mission from the pause menu. That case was not played through.

## Extras: outfits and Full Equipment

The retail game has an Extras menu. It is greyed out until you find an outfit during a mission. Here it is always open.

1. Go to **Options > Extras**.
2. Move to **Enable Outfit** and press 5 to tick it.
3. Move down to the outfit's name and press 5 for the list.
4. Choose an outfit with 5.
5. Press the right soft key (**Accept**), then start or load a mission.

| Outfit | Model file |
|---|---|
| Pandora Sam | `Sam_Camouflage.mesh` |
| Camouflage Sam | `Sam_Fisher_Manche_courte.mesh` (French for "short sleeve") |
| National Guard | `S03_national_guard_00.mesh` |
| Masked Sam | `Sam_Fisher_mask.mesh` |
| Displace Mercenary | `displace_mercenary_00.mesh` |
| Thermal Suit Sam | `Sam_thermo_suit.mesh` |
| Snow Guard | `displace_mercenary_sergeant_00.mesh` |
| Argus Mercenary | `Coop_Mercinary.mesh` |
| Shadownet Agent | `shadownet_00.mesh` |

The outfits change how Sam looks. No code was seen that gives them other abilities, but that was not searched for thoroughly.

**Full Equipment** in this menu has the same effect as C+6, which also works in the middle of a mission. If either is on, you have the equipment.

**Your choices are kept.** Both ticks and the chosen outfit are saved as soon as you change them, and they are back the next time you start the game. The original game does not do this: it never saves the ticks, it does not save the outfit when you choose it, and it switches the ticks off whenever a replay or the demo on the title screen has run.

**Where the outfit is not used:** the demo and replays, as in the original. The restored choice is applied to single-player missions only, so that multiplayer keeps the original's rule.

No other weapons were found to unlock. Full Equipment is all there is.

## Missions

All ten can be chosen under **Single-Player > Missions**: Training, Lighthouse, Bank, Penthouse Part I, Penthouse Part II, Displace, Hokkaido, Battery, Machi Yakko Hotel and Kokubo Sosho. **New Game** still starts at Training.

**Reset Profile** in the options still deletes your settings, scores and saved games. In this version the extras and missions stay open afterwards.

## The secret key combination in the original game

The developers left a way to unlock all of this in the retail game. It works on an untouched copy too:

1. Go to **Options > Reset Profile**.
2. Move up to **Yes**. Do not confirm it yet.
3. Hold **Left** on the control pad and the **3** key.
4. While holding both, press the **left soft key** (Select).

**This deletes the profile and all saved games first**, because it really does reset the profile. Then it opens the extras and all missions. This version does not need it.

It was found in the code and then tried on the untouched retail game, where it worked.

## N-Gage Arena content

No outfits, weapons or missions from N-Gage Arena were found. The game's Arena texts are about logging in, sending scores, rankings and downloading replays of other players' runs. The outfits are ordinary secrets inside the game, and their models were on the card all along.

## Installing

You need Python 3 and your own dump of retail version 1.0.240.

1. Install the assembler the script uses: `pip install keystone-engine`
2. Copy `system/apps/6r73/6r73.app` out of your dump.
3. Run `python3 patch_6r73_debug_keys.py 6r73.app 6r73_patched.app`
4. Keep the original somewhere safe. Rename `6r73_patched.app` to `6r73.app` and put it back in its place.
5. Load the game as usual, for example by importing it in [Project ITERUM](https://github.com/razvang-dev/project-iterum).

**Clean install:** nothing else is needed. The first start creates a new profile with everything open.

**With an existing profile:** it is kept, and everything is opened in it. The game stores this in the profile, so it stays open if you go back to the original version.

**On a real N-Gage:** not tested. The dump needs whatever your original retail dump needs to run from a card. The patch neither adds nor removes any copy protection.

## What was found

**Retail still contained the cheats.** The object that holds the cheat switches is in both builds, and so are the places that check it. The function that flips a switch was still in retail too, but nothing called it any more.

**What retail had lost** was the code that reads the C+number keys, the code that draws the overlay, and all of the overlay's text.

**Retail has five switches, the press build four.** The first four mean the same in both. The fifth is checked in one place only: the start of the "mission failed" routine, which it skips. The original developers' name for it is not in the file, so "No mission fail" is a name given here.

**The key numbers are identical** in both builds. Retail never asks for the C key in its own code, so using it for this takes nothing away.

**Why the game stands still while C is held:** the press build skips the whole frame as long as C is down. That is also why the effect shows only on release. This version does the same.

**Room ID never worked.** The press build prints `room ID : -65536` twice, always. The compiled code passes a constant instead of the room's number.

**C+3 does nothing you can see.** In the press build it flips a flag. Code runs when the flag is set, but its result is never used.

**The version text of the press build says 1.0.73**, although the dump is named 1.0.72.

**Retail draws differently.** The press build draws directly into the picture that goes to the screen. Retail draws into a separate buffer and copies it at the end. The first attempt at this patch drew after that copy, so its text never appeared. It now draws just before the copy.

**Several data fields moved** between the builds, so the press code could not simply be copied over. The table is in the technical reference.

**The unlocking is one number in the profile.** Each bit stands for one item: bit 0 is Full Equipment, bit 1 is Enable Outfit, and bits 10 to 18 are the nine outfits. A second number says how many missions are open. Missions award outfits through a script command that sets one of these bits.

**How a mission really unlocks an outfit.** The script command calls one routine in the game. It sets the outfit's bit. If it is an outfit and Enable Outfit is not unlocked yet, it also sets that bit and selects this outfit as the chosen one. It does not touch the ticks and does not save by itself. Unlocking the outfits that way would therefore not have kept them switched on. That is why this version saves the ticks instead.

**Extras and scores.** When a mission starts with one of the two ticks on, the game clears a value in the mission's data. It is probably there to keep such runs out of the score rankings. This was left alone.

**A third build, 1.0.214,** was looked at too. Its program file is from 11 February 2005; the press build's is from 14 December 2004. Its debug keys are already gone, as in retail, but the five cheats are still in the code. So the debug keys were taken out between those dates.

**Loading time**, measured in ITERUM as phone time from inserting the card to the game's first picture. The starting state of the phone matters, so all three were started from the same two saved states:

| Build | State A | State B |
|---|---|---|
| Retail 1.0.240, untouched | 16.8 s | 33.9 s |
| Retail 1.0.240, with the debug keys | 16.8 s | 33.9 s |
| Press 1.0.72 | 61.3 s | 77.4 s |

Retail is about 44 seconds faster in both, and the patch does not change that. In state B, the phone takes about 17 seconds longer to open any version of the game. The final version, with everything unlocked, took 33.6 to 33.9 seconds from state B. Eight further starts each of the untouched and the patched game from state B all took 33.9 seconds.

## What was changed

2,148 bytes of new code and text were added to the end of the program's code. Fourteen existing instructions were changed.

For the debug keys and cheats:

- One makes the main game object larger, from 92 to 132 bytes, to hold the overlay's settings and counters.
- One sets those new fields when the game starts.
- One reads the C+number keys, once per frame.
- One counts logic updates.
- One counts drawn pictures.
- One draws the overlay just before the finished picture is copied to the screen.

For the unlocking:

- One opens everything after the profile has been loaded.
- Two open everything in a new or reset profile.
- One keeps the missions open after Reset Profile.

For keeping the choices in the Extras menu:

- One saves the ticks when they change.
- One saves the outfit when it is chosen.
- One brings the ticks back when the Extras menu is opened.
- One brings them back when a single-player mission starts.

The new code calls the game's own functions for text, keys and cheats. It adds no imports. It was written for retail by following how the press build behaves; no block of the press build's program was pasted in.

## Differences from the press build

| | Press build | This version |
|---|---|---|
| Version line | 1.0.73 | 1.0.240 |
| Room ID | two lines, always -65536 | left out |
| C+3 | flips a flag without visible effect | does nothing |
| C+8 | nothing | No mission fail |
| Extras and missions | not looked at | all open, choices kept |
| `obj` | 29 at the start of training | 8 at the same spot |
| `Latency` in multiplayer | shown in full statistics | left out |
| `Teleported` message | text exists, but nothing was found that triggers it | left out |

The `obj` difference comes from the game itself. Retail counts an object after a check that can skip it, probably for whether it is visible.

## What was tested

All tests ran in Project ITERUM v0.51.1 for Linux, as an N-Gage QD (RH-29) with firmware V04.10.

**Compared with the press build at the start of training:** camera 64, 880, 537; player 64, 640, 384; rotation 0, 0, 0; 1 character; 4 rooms; 50 quads. Both builds show the same values.

**Confirmed by trying it:**

- Every combination in the table switches on and off, and its label follows.
- Position, camera and rotation change with movement.
- SkipUpdate stops movement and releases it again.
- Full equipment changes the ammunition display.
- With C+7 on, the first training door was opened and walked through.
- No mission fail: a test build called the game's own "died" routine directly. With the switch on, play went on. With it off, "MISSION FAILED" and the statistics screen came up. This test key is not in the released file.
- Pausing, quitting to the menu, the Lighthouse demo and leaving the game, all with the overlay on.
- The C-key switches are off again after the game is closed and reopened.

- Extras and missions are open at the first start with a new profile, after a restart, and right after Reset Profile.
- All nine outfits were chosen from the menu and seen in the game.
- The last mission, Kokubo Sosho, was started from the mission list with an outfit and all five cheats on.
- The secret key combination, on the untouched retail game.

- Ticks and outfit are kept after closing the game, switched on or off, each on its own.
- They are still there after the title screen's demo, and the demo itself shows Sam in his usual suit.

These tests were spread over several versions of the patch while it was made. With the final version, the saving, the demo, a training mission, and Kokubo Sosho with the overlay and four cheats were tried.

**Not tested:**

- A real N-Gage or N-Gage QD, and the original N-Gage (NEM-4) in the emulator
- Invincibility and invisibility against enemies
- A door that is actually locked
- Real failures during play, such as death or an alarm, with C+8 on
- Multiplayer and N-Gage Arena, including outfits in multiplayer
- Outfits in story scenes, and finding an outfit in a mission when it is already open
- Whole missions or long sessions
- How the switches affect saved games. Keep a separate save if yours matters

## Known limits

- The overlay costs a little speed, as drawing text always does. The cost was not measured separately.
- The overlay is not drawn on loading screens or during films.
- The font and the black background are fixed, as in the press build.

## Using the patch script

`patch_6r73_debug_keys.py` makes all of these changes to an untouched retail file. It contains no game data.

```
pip install keystone-engine
python3 patch_6r73_debug_keys.py 6r73.app 6r73_patched.app
```

Rename the result to `6r73.app` and put it in place of the original. The script checks the SHA-256 of its input and refuses any other version.

| File | Size | SHA-256 |
|---|---|---|
| Original retail `6r73.app` | 1,452,252 | `d7fbac998c14ec06b75780c447b0b8a1f90e08def61198b209b05eb227b279d5` |
| Patched `6r73.app` | 1,454,400 | `b23c541a66573ffb7a5251c2740e34e37e08db8506ab31273668ffcf49ef50c5` |
| Press build `6R73.APP`, for reference | 1,198,532 | `95c7f6b194f4a07043db041339e7962b70ab31f218a68d9ab24f20d175a5716a` |

To undo the change, put the original `6r73.app` back.

## Technical reference

The file is an uncompressed EPOC E32 image with ARM code, linked at `0x10000000`. File offset = address - `0x10000000` + `0x7C`.

### Changed instructions

Bytes are in file order.

| Address | File offset | Before | After | Purpose |
|---|---|---|---|---|
| `0x10060728` | `0x0607A4` | `0460a0e1` | `4bed03eb` | Extras menu opens: bring the ticks back |
| `0x10060B70` | `0x060BEC` | `0700a0e1` | `40ec03eb` | Extras menu: save the ticks if changed |
| `0x100610F0` | `0x06116C` | `2c6080e5` | `f1ea03eb` | Outfit chosen: save |
| `0x100952E8` | `0x095364` | `00c0a0e1` | `a51a03ea` | Copy to screen: draw the overlay first |
| `0x100C75D4` | `0x0C7650` | `6a0100eb` | `815102eb` | After loading the profile: unlock everything, restore the ticks |
| `0x100C7640` | `0x0C76BC` | `185084e5` | `ac5102eb` | New profile: unlock everything |
| `0x100C7644` | `0x0C76C0` | `245084e5` | `0000a0e1` | New profile: do not close the missions |
| `0x100C78EC` | `0x0C7968` | `cc83feeb` | `065102eb` | After a profile reset: open the missions |
| `0x100D390C` | `0x0D3988` | `0a00000a` | `ef20020a` | Mission starts: bring the ticks back |
| `0x100ECDD0` | `0x0ECE4C` | `5b0000ea` | `d5bb01ea` | Main loop: read keys, SkipUpdate |
| `0x100ECF40` | `0x0ECFBC` | `017087e2` | `82bb01ea` | Main loop: count an update |
| `0x100ECFB4` | `0x0ED030` | `0fe0a0e1` | `69bb01ea` | Main loop: draw, count a picture |
| `0x100F491C` | `0x0F4998` | `5c00a0e3` | `8400a0e3` | Object size 0x5C to 0x84 |
| `0x100F492C` | `0x0F49A8` | `56dfff1b` | `999c011b` | Constructor: set the new fields |

### Changed header fields

| Offset | Field | Before | After |
|---|---|---|---|
| `0x18` | Code checksum, the sum of all 32-bit words | `0x55192306` | `0xB4A3D401` |
| `0x30` | Code size | `0x15BB98` | `0x15C3FC` |
| `0x6C` | Offset of the imports | `0x15BC14` | `0x15C478` |
| `0x70` | Offset of the relocations | `0x15C4D8` | `0x15CD3C` |

The size of the text section stays as it was, because the loader finds the import table through it. Imports and relocations are moved but not altered. The new code works at any address and needs no relocations.

### New code: `0x1015BB98` to `0x1015C3FC`

| Address | Routine |
|---|---|
| `0x1015BB98` | Constructor wrapper |
| `0x1015BBE0` | Profile loaded: unlock, restore the ticks, check the saved outfit |
| `0x1015BC2C` | Bring the ticks back |
| `0x1015BC44` | Get the profile manager |
| `0x1015BC5C` | Extras menu opened |
| `0x1015BC78` | Ticks changed: save |
| `0x1015BCBC` | Outfit chosen: save |
| `0x1015BCD0` | Mission starts |
| `0x1015BCF8` | Unlock everything |
| `0x1015BD0C` | Profile reset: open the missions |
| `0x1015BD2C` | Key hook |
| `0x1015BD50` | Update hook |
| `0x1015BD60` | Draw hook |
| `0x1015BD84` | Copy-to-screen hook |
| `0x1015BDD0` | FPS counter |
| `0x1015BE00` | Get the cheat manager |
| `0x1015BE30` | Is a cheat on |
| `0x1015BE58` | Toggle a cheat |
| `0x1015BE78` | Key handler |
| `0x1015BF80` | Overlay |
| `0x1015C1CC` | Find the camera's or player's object safely |
| `0x1015C1EC` | Format a line |
| `0x1015C220` | Draw a line |

The text follows the code.

### New fields of the game object

| Offset | Content |
|---|---|
| `0x5C` | Overlay mode: 0 off, 1 cheat list, 2 full. Starts at 1 |
| `0x60` | SkipUpdate |
| `0x64` | Y position of the next line |
| `0x68` | FPSUpdate: time, count, result |
| `0x74` | FPSDraw: time, count, result |
| `0x80` | Set while the main loop draws, so that loading screens get no overlay |

### Game functions in both builds

| Function | Press | Retail |
|---|---|---|
| Main loop | `0x100BC898` | `0x100ECD04` |
| Debug key handler | `0x100BD090` | removed |
| Draw one overlay line | `0x100BD304` | removed |
| Get the manager list | `0x100B71CC` | `0x100E61C0` |
| Get a manager by number | `0x100E1934` | `0x101170A0` |
| Cheat manager: create | `0x1003EA5C` | `0x10045CD8` |
| Cheat manager: toggle | `0x1003EAD8` | `0x10045D54` |
| Cheat manager: is on | `0x1003EB04` | `0x10045D80` |
| Key is down | `0x10075334` | `0x100873CC` |
| Key newly pressed | `0x10075358` | `0x100873F0` |
| Find a font | `0x100811D8` | `0x10095148` |
| Draw text | `0x1005A11C` | `0x100643F8` |
| Draw a rectangle | `0x10081988` | `0x10095D10` |
| Mission failed | not identified | `0x100D646C` |

### Fields that moved

| Data | Press | Retail |
|---|---|---|
| Player's position and rotation, pointer | `+0x48` | `+0x4C` |
| Character counter | `+0x2740` | `+0x273C` |
| Room counter | `+0x2744` | `+0x2740` |
| Quad counter | `+0x2748` | `+0x2744` |
| Object counter | `+0x2750` | `+0x274C` |
| Cheat master switch | `+0x0C` | `+0x0E` |

### Cheat switches

The cheat manager is manager number 13. Its switches are one byte each, from `+0x04`.

| Number | Cheat | Keys | Places that check it in retail |
|---|---|---|---|
| 0 | Invincibility | C+5 | 1 |
| 1 | Invisibility | C+4 | 2 |
| 2 | Full equipment | C+6 | 22 |
| 3 | Open all doors | C+7 | 1 |
| 4 | No mission fail | C+8 | 1 |

### Profile fields

The profile manager is manager number 6. Its data is stored in `c:\system\apps\6R73\profile.dat`.

| Offset | Content | Saved |
|---|---|---|
| `0x18` | Unlock bits: 0 Full Equipment, 1 Enable Outfit, 10 to 18 outfits | yes |
| `0x24` | Number of open missions. The game cuts it down to the real number | yes |
| `0x28` | Ticks in the Extras menu, same bit numbers | not by the original |
| `0x2C` | Chosen outfit, 10 to 18 | yes |

This version keeps the ticks in three bits of `0x18` for which no use was found in the original game: bit 20 for Full Equipment and bit 21 for Enable Outfit, both 0 when the tick is on, and bit 22 as a sign that the other two are valid.

| Retail routine | Address |
|---|---|
| Load the profile | `0x100C7B84` |
| Save the profile | `0x100C792C` |
| Set a new profile's values | `0x100C761C` |
| Reset the profile and delete saved games | `0x100C76AC` |
| Is an item unlocked | `0x10117638` |
| Unlock one item | `0x100C7DDC` |
| Unlock everything | `0x100687BC` |
| Reset Profile confirmation, with the secret keys | `0x100D91D0` |

### Key numbers

The game turns Symbian scan codes into its own numbers: keys 0 to 9 are 1 to 10, C (scan code 1) is 23, Left is 19 and the left soft key is 15.

## Credits

**RazvanG**: research, development, game dumps, Project ITERUM and the N-Gage SDK · [github.com/razvang-dev](https://github.com/razvang-dev)

All testing was done in Project ITERUM. The patch is assembled with Keystone, and the analysis used Capstone.

Tom Clancy's Splinter Cell and the game's data belong to their owners. This is an unofficial modification.
