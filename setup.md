# 🛠️ Installation Guide

[← Back to README](README.md) · 🇧🇷 [Português](Portugues_BR/setup.md)

This guide takes you from zero to a running AmongMC server. **You don't need any previous experience hosting Minecraft servers**, just follow the steps in order. It should take about 10 to 15 minutes.

## Contents

1. [What you will need](#1-what-you-will-need)
2. [Download the project](#2-download-the-project)
3. [Install the server pack](#3-install-the-server-pack)
4. [Adjust the memory (optional)](#4-adjust-the-memory-optional)
5. [Linux users: one extra step](#5-linux-users-one-extra-step)
6. [Discord voice synchronization (optional)](#6-discord-voice-synchronization-optional)
7. [Start the server](#7-start-the-server)
8. [Let your friends connect](#8-let-your-friends-connect)
9. [Troubleshooting](#9-troubleshooting)

---

## 1. What you will need

- A computer to host the server (Windows, Linux, or macOS). It has to stay on while people are playing.
- **Java 25** installed on that computer. You can download it for free at [adoptium.net](https://adoptium.net) (choose version **25**).
- About **4 GB of free RAM** for the server.
- An internet connection.

> 💡 You can also play on the same computer that hosts the server.

## 2. Download the project

The easiest way:

1. On the GitHub page of this project, click the green **Code** button.
2. Click **Download ZIP**.
3. Extract the ZIP file to a folder of your choice (for example, `C:\AmongMC`).

If you are used to Git, you can clone the repository instead.

## 3. Install the server pack

Open the folder you extracted and run the installer for your system:

- **Windows:** double-click `install.bat`
- **Linux / macOS / Git Bash / WSL:** run `./install.sh` in a terminal

This downloads Paper (the server software) and all the plugins listed in `plugins.json`. Wait until it finishes. It may take a few minutes.

> 💡 If Windows shows a "Windows protected your PC" warning, click **More info** → **Run anyway**.

**About the Minecraft EULA.** Minecraft servers require you to accept [Mojang's EULA](https://aka.ms/MinecraftEULA). You have two options:

- Run the installer with `--accept-eula` (for example, `install.bat --accept-eula` in a terminal). By doing this, you agree to the EULA.
- Or run the installer normally. It will create a file named `eula.txt`. Open it and change `eula=false` to `eula=true`.

**If a plugin fails to install.** Sometimes a plugin can't be downloaded automatically (for example, because of Cloudflare protection on SpigotMC). In that case:

1. Download the plugin manually from its official page.
2. Place it in the `server/plugins/` folder, making sure the version matches the one listed in `plugins.json`.
3. If you believe it's a bug, please open an Issue.

## 4. Adjust the memory (optional)

**Most people can skip this step.** The server is set to use **4 GB** of RAM, which proved to be enough during testing.

If you need to change it:

1. Open `server/start.bat` (Windows) or `server/start.sh` (Linux / macOS) with a text editor, such as Notepad.
2. Find the `-Xms` and `-Xmx` values and change them to the amount you want (for example, `-Xms6G -Xmx6G` for 6 GB).

> ⚠️ Use the file **inside the `server` folder**. The `start.bat` in the project's root folder is just a shortcut.

## 5. Linux users: one extra step

The project includes both `start.bat` (Windows) and `start.sh` (Linux / macOS). On Linux, use `start.sh`.

Also open `server/spigot.yml` and change the `restart-script` setting from `start.bat` to `start.sh`, so the server can restart properly.

## 6. Discord voice synchronization (optional)

AmongMC can automatically mute and unmute players in a Discord voice channel during games. **Skip this step if you don't need it.**

To set it up:

1. Create a bot in the [Discord Developer Portal](https://discord.com/developers/applications) (or use an existing one). If you have never done this, a quick internet search will show the whole process, which takes just a few minutes.
2. Invite the bot to the Discord server where the games will take place.
3. Open the file below with a text editor. As a shortcut, you can open it with **`DiscordSetup.lnk`**, located in the project's root folder.

   ```text
   server/plugins/Skript/scripts/changeme.sk
   ```

4. Fill in the following information, **inside the quotation marks**:
   - Bot token
   - Server ID (Guild ID)
   - ID of the voice channel used for the games

## 7. Start the server

Run `start.bat` (Windows) or `./start.sh` (Linux / macOS / Git Bash / WSL) from the project's root folder.

A console window will open. **Keep it open**, since it is the server itself. On the first start, Paper downloads the libraries it needs, so it can take a little longer. When you see a message saying **`Done`**, the server is ready.

Now:

1. Open Minecraft, go to **Multiplayer** → **Add Server**, and use the address `localhost` (if you are on the same computer as the server).
2. Make yourself an **operator** (OP) by typing this in the server console and pressing Enter:

   ```text
   op <your nickname>
   ```

3. You can now start games. See **[gameplay.md](gameplay.md)**.

To **shut the server down safely**, type `stop` in the server console.

## 8. Let your friends connect

To play over the internet, your friends need a way to reach your computer. Here are the options, from easiest to hardest.

### Same house or Wi-Fi

Everyone on the same network can connect using the host computer's local IP address (for example, `192.168.0.10`). No extra setup needed.

### Over the internet (recommended: a VPN)

A virtual private network (VPN) program makes everybody look like they are on the same network, without exposing your computer to the internet.

- **[Radmin VPN](https://www.radmin-vpn.com)**: best for groups where **everyone plays on Java Edition on a computer**.
- **[ZeroTier](https://www.zerotier.com)**: use it when **some players are on Bedrock Edition**.

The general idea is the same for both:

1. Everyone installs the program.
2. The host creates a network, and everyone else joins it.
3. The host shares the IP address that the VPN program shows for their computer.
4. Players use that IP as the server address in Minecraft.

### Port forwarding (not recommended)

You can also host through **port forwarding** on your router, but **this is not recommended**.

> ⛔ **Never enable a DMZ on your router to host the server.** It exposes your computer directly to the internet and is a serious security risk.

### How players join

- **Java Edition:** **Multiplayer** → **Add Server** → type the server address followed by `:` and the port (`25565` by default).
> Example: `192.168.0.10:25565`
- **Bedrock Edition:** **Servers** → **Add Server** → type the server address and the port (`19132` by default).

## 9. Troubleshooting

| Problem | What to try |
|---------|-------------|
| The server window closes immediately | Java 25 is probably missing or is an older version. Install Java 25 from [adoptium.net](https://adoptium.net). To see the error, open a terminal in the project folder and run the start file from there. |
| "Failed to bind to port" | Another server is already running on this computer. Close it and try again. |
| Friends can't connect | Check that everyone is in the same VPN network and using the right IP. If your firewall asks whether to allow Java, allow it. |
| A plugin failed to download | Download it manually (see [step 3](#3-install-the-server-pack)). |
| The game won't start | The player starting the game needs to be an operator. See [gameplay.md](gameplay.md). |

---

## 🎉 Done!

Your server is ready. To learn the game mechanics and discover everything that is implemented, read **[gameplay.md](gameplay.md)**.
