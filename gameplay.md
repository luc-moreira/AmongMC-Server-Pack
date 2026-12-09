# 🎮 How to Play

[← Back to README](README.md) · 🇧🇷 [Português](Portugues_BR/gameplay.md)

## Contents

1. [Welcome to AmongMC](#1-welcome-to-amongmc)
2. [Recommended settings](#2-recommended-settings)
3. [Before you start](#3-before-you-start)
4. [The lobby](#4-the-lobby)
5. [Game settings](#5-game-settings)
6. [Meetings and voting](#6-meetings-and-voting)
7. [Commands](#7-commands)
8. [Chat](#8-chat)
9. [Hats, levels, and achievements](#9-hats-levels-and-achievements)
10. [Joining or leaving during a game](#10-joining-or-leaving-during-a-game)
11. [Bedrock Edition compatibility](#11-bedrock-edition-compatibility)

---

## 1. Welcome to AmongMC

The goal is simple:

- **Crewmates** must complete all their tasks, or find out who the impostors are before it's too late.
- **Impostors** must eliminate the crew and stop the tasks from being completed, using sabotages, lies, and a lot of nerve.

During a game, pay attention to how the other players behave, report bodies when you find one, and take part in meetings to discuss and vote. But be careful: accusing the wrong person can cost the crew the whole game.

Some tasks have their own minigames. If you fail one, you can usually just try again.

Have fun!

---

## 2. Recommended settings

AmongMC works best with a few adjustments to your Minecraft settings. Please check the section that matches your game version.

### ☕ Java Edition

- **If you use performance mods such as OptiFine or Sodium, you must keep the Fog option turned ON** (**Settings → Graphics → Details**). With fog turned off, parts of the map can become visible when they shouldn't, which spoils the game.
- Avoid using the largest GUI scale. An intermediate scale is strongly recommended.

### 📱 Bedrock Edition

AmongMC was developed with Java Edition as the priority. You can play on Bedrock, but some features may behave slightly differently because of the platform's limitations (see [Bedrock Edition compatibility](#11-bedrock-edition-compatibility)).

For the best experience, use these settings:

**Video**

| Setting | Recommended value |
|---------|-------------------|
| HUD opacity | 30% to 50% |
| User interface | Classic |
| Interface scale | 60% to 80% |

**Touch controls**

| Setting | Recommended value |
|---------|-------------------|
| Joystick visibility | Always hidden, or only when in use |
| Sneak | Hold button |

These settings improve compatibility with the minigame's interface and make the game more comfortable to play.

---

## 3. Before you start

To start a game, **at least one player must be a server operator (OP)**.

This can be done in the server console with:

```text
op <nickname>
```

### Changing the language

The game is available in **English** and **Portuguese**. To change it:

1. Make sure you are an operator (OP).
2. Right-click the **compass** to open the game settings.
3. In the **General** row, click the **book** (language option) until the language you want is shown.

---

## 4. The lobby

When you join the server, all players appear in the lobby.

In your hotbar you have items to customize your character:

- 🎨 **Choose color**
- 👒 **Choose hat**
- 🏆 **Achievements** (a book)

Operators also receive a **compass**, which opens the game settings menu.

### Number of players

A game needs between **4 and 15 players**. `/start` refuses to start with fewer or more. The recommended number is **5 to 10 players**.

**Testing alone?** Operators can type `/debugmode` to turn on debug mode: the player limits are ignored and the game never ends by itself. Type it again to turn it off.

---

## 5. Game settings

Operators can open the settings menu by right-clicking the **compass** or by typing `/config` (or `/settings`). Almost every aspect of the game can be configured there, and the names of the settings are self-explanatory. The menu is organized in rows:

| Row | What it controls |
|-----|------------------|
| **General** | Number of impostors, tasks per player, player speed, dynamic tasks, task bar, language, and more |
| **Impostors** | Kill cooldowns, kill range, and how impostors know each other |
| **Meetings** | Meeting limit, cooldowns, meeting duration, anonymous votes, and showing who was ejected |
| **Sabotage** | Sabotage cooldowns and the time limits of each sabotage |

Left-click and right-click on a setting to increase or decrease its value. The lobby scoreboard shows the most important settings at a glance.

> **Important:** only one player should edit the settings at a time. Simultaneous changes may cause unexpected behavior.

### Meeting duration

Sets how long a meeting lasts.

- Goes from **30 to 300 seconds**, in steps of **30 seconds**.
- Going below 30 or above 300 switches it to **Disabled**. When disabled, the meeting only ends once **everyone has voted**, no matter how long it takes.
- When a time limit is set, the meeting ends as soon as everyone has voted **or** the time runs out.
- **Players who didn't vote before the time ran out don't count as a skip.** Their vote simply counts for nothing.

During meetings, the scoreboard shows the time left, how many players are alive, and how many have already voted. Impostors see it too.

### Impostors know each other

Defines what impostors know about each other, and whether they have a private chat:

| Option | What it means |
|--------|---------------|
| **No** | Impostors don't know who the other impostors are |
| **Yes, no chat** | Impostors know each other, but have no private chat |
| **With chat in meetings** | Impostors know each other and can use the private chat during meetings |
| **With chat always** | Impostors know each other and can use the private chat at all times |

If there is **only one impostor**, this setting (and any other setting that needs more than one impostor) is hidden from the menu and the scoreboard.

---

## 6. Meetings and voting

A meeting starts when a player **reports a body** or **calls an emergency meeting**. During a meeting, everyone gathers, discusses, and votes on who to eject, or skips the vote.

- Open the voting menu by right-clicking the **book** in your hotbar, or by typing `/vote`.
- Ghosts can't vote.
- Depending on the settings, votes may be anonymous, and the ejected player's role may be revealed.
- Players can talk normally during meetings. See [Chat](#8-chat).

---

## 7. Commands

### Operators only

| Command | What it does |
|---------|--------------|
| `/start` | Starts a new game |
| `/end` | Ends the current game |
| `/settings` | Opens the game settings menu |

> **Warning:** be careful not to type `/stop` by mistake... this command shuts down the **entire server**. I made this mistake about 20ish times during development, so hopefully you won't make the same mistake.

### Player commands

| Command | What it does |
|---------|--------------|
| `/all <message>` | Sends a global message to all players during a game |
| `/imp <message>` | Sends a message to the impostor chat (**impostors only**) |
| `/vote` | Opens the voting menu during a meeting |
| `/hat` | Opens the hat selection menu |
| `/color` | Opens the color selection menu |
| `/achievements` | Opens the achievements menu |

> Commands work in both English and Portuguese, regardless of the language chosen for the game.

---

## 8. Chat

The chat adapts to the game state and to the player's status.

| Game state | Alive players | Dead players (ghosts) |
|------------|---------------|-----------------------|
| **Lobby** | Normal chat ✅ | - |
| **Meeting** | Normal chat ✅ | Normal chat ✅ (with `/all`) and ghost chat (default) |
| **Running (gameplay)** | **Blocked** ❌. Use `/all` | Normal chat ✅ (with `/all`) and ghost chat (default) |

**Key behaviors:**

- While alive and playing, typing in the chat shows a reminder: *"You cannot chat while alive during the game. Use /all to speak to everyone."*
- Ghosts have a **[Dead]** tag next to their name.
- `/all` messages are prefixed with **[All]** (alive players) or **[All - Dead]** (ghosts).
- Names in chat use each player's color.
- In the lobby and at the end of the game, `/all` isn't needed.

### 🕵️ Impostor chat

When the **Impostors know each other** setting allows it, impostors have a private chat that only other impostors can read.

- Use `/imp <message>` to talk in it. Only impostors can use this command.
- **With chat in meetings:** the impostor chat can only be used during meetings.
- **With chat always:** the impostor chat can be used at any time. While the game is running, **whatever an impostor types in the normal chat goes to the impostor chat**. Use `/all` to talk to everyone instead.
- **Ghosts can read all chats, including the impostors' chat, but can't speak in it.**
- Messages have an **[Impostor]** tag.
- The impostor chat is turned off when there is only one impostor.

---

## 9. Hats, levels, and achievements

### Achievements and XP

Complete achievements to earn **XP**. Open the achievements menu with `/achievements` or with the book in your hotbar.

There are a few kinds of achievements:

- **Counter:** repeat an action several times (e.g., complete 100 tasks)
- **Milestone:** reach a specific goal once (e.g., win 1 game)
- **Tiered:** several levels with growing rewards (e.g., sabotage 5, 25, and 100 times)
- **Collection:** complete a set of related goals (e.g., every type of task)
- **Secret:** hidden until you unlock them

Your **level** is shown on Minecraft's experience bar.

### Hats

Hats are cosmetic items that appear on your character's head. They are **unlocked by leveling up**.

**How to unlock hats:**

1. **Complete achievements** to earn XP.
2. **Level up** when you reach the XP needed for the next level.
3. **Every level unlocks 1 random hat**, out of the 27 available.

**Choosing a hat:**

- Use the **Choose hat** item in your hotbar or the `/hat` command (alias `/chapeu`).
- Unlocked hats are shown in **green**. Locked hats appear as **red barriers** marked "(Locked)".
- The first slot is the **colored helmet** (your player color), and the second is **no hat**.

---

## 10. Joining or leaving during a game

AmongMC handles players joining or leaving during a game:

- If a player joins without having taken part from the beginning, they join as a **spectator**. They can only watch and don't affect the game in any way.
- If a player who was part of the game leaves and comes back **during the same game** (and it isn't ending yet), everything is kept as it was: same role, same tasks, same alive or dead status. If a meeting is happening, they are sent to the meeting room. Otherwise they continue where they were.
- Data from a previous game is never restored: if someone left during another game, they join the new one as a spectator.
- **The game never waits for someone who left.** Only the players who are online count for the win conditions. For example, if the last impostor leaves, the crewmates win.
- **Coming back a second time kills you.** Leaving and rejoining once is allowed, but if a player reconnects a second time in the same game and is still alive, they are eliminated. This stops players from abusing disconnections.
- **Leaving during a vote:** the votes that player had received are cancelled and the players who voted for them are told to vote again. If less than 10 seconds were left, the timer goes back to 10 seconds. If the player leaves during the ejection itself, they are still ejected normally.

---

## 11. Bedrock Edition compatibility

AmongMC was developed with **Minecraft Java Edition** as the main target.

**Bedrock Edition** players may run into some limitations because of the differences between the two versions of Minecraft.

Some tasks were deliberately replaced with simpler alternatives on Bedrock Edition, because they were too difficult or inconsistent to perform on that platform.

Even so, any bug you find should be reported. See the [recommended Bedrock settings](#-bedrock-edition) for the best experience.

---

## 🎉 Have fun!

If you find any bugs, have suggestions, or would like to contribute to the project, feel free to open an **Issue** on GitHub.

Have fun!
