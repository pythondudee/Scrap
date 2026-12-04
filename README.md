# Scrap

> A Discord bot, and the first project I ever coded.

## About

Scrap started in 2022, when I was first learning Python and the Discord API. I built it entirely on my own as a hobby project. It's archived here as a snapshot of where I started, so it's outdated by today's standards, but I'm keeping it as it was.

The bot was created on April 14, 2022.

## Files

| File | Description |
|------|-------------|
| `scrap(old_code).py` | The original bot from 2022. Last edited **7 August 2023**. |
| `scrapNEW.py` | A cleaned-up rewrite of the bot's setup, using explicit intents. The commands were not carried over. |
| `scrap_tinker_test.py` | A scratch file I used for testing ideas. Mostly commented-out code. |

## Features (original version)

All commands use the prefix `$crap`.

| Command | What it does |
|---------|--------------|
| `$crap help` | Shows the command list |
| `$crap say {msg}` | Makes the bot say something and deletes your message |
| `$crap ping {userid} {msg}` | Pings a user with a message |
| `$crap _all {msg}` | Announces with an `@here` tag |
| `$crap purge {amount}` | Bulk-deletes recent messages |
| `$crap math expo x^y` | Calculates a power |
| `$crap math sqrt x` | Calculates a square root |

It also had some extras:

- Auto-replies with videos or images when certain words or emojis appear in chat
- Reacts to certain names with letter emojis
- `myid` replies with your Discord user ID
- Logs every message it sees to the console
- Sets a custom "listening to" status on startup

## Screenshots

![The $crap help command](screenshots/help-command.jpg)
*The help menu, still working in January 2026.*

![The $crap math sqrt command](screenshots/math-sqrt.jpg)
*The square root command, from July 2022.*

![The bot's profile](screenshots/bot-profile.jpg)
*The bot's profile page.*

## Tech

- Python
- [discord.py](https://github.com/Rapptz/discord.py)

## Status

**Archived.** I'm not maintaining this anymore, and the code doesn't reflect how I write today.

## Why keep it?

It may not be much, but it was the first project I ever coded, all by myself.
