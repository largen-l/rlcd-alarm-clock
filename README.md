# RLCD alarm clock

A bedside alarm clock, voice assistant and music player for Home Assistant, built with ESPHome on the
**Waveshare ESP32-S3-RLCD-4.2** (a 400 × 300 black and white reflective screen with a speaker and two microphones).

![The four clock faces, idle and playing music](docs/images/faces.png)

> [!IMPORTANT]
> **Made mostly by AI.** Claude, Anthropic's AI model, wrote nearly everything here: the firmware changes, the
> Home Assistant files, the screen designs, the sound tuning and this documentation. The repository owner chose
> the hardware, decided what the clock should do, ran it on the real device and reported what worked. They did not
> write the code and do not claim to have. No one has reviewed it line by line, so read it before you rely on it.

**Status:** early, and tested on one clock only. Alarms, voice control, music, album covers, the four faces and echo
cancelling have run on it. The time chip's wake-up alarm and the battery saver have passed ESPHome's configuration
check and desktop simulations, but are not confirmed on the hardware yet. Keep a second alarm.

## What it does

- **Alarms that run on the clock itself**, so they ring without Wi-Fi or Home Assistant: a regular alarm, a one-time
  alarm, skip next, snooze, and a tone that starts quietly and gets louder.
- **Voice:** wake word on the device, tap-to-talk, timers, "stop" while it rings.
- **Music** through Music Assistant, with song details and album covers adjusted to look good in pure black and white.
- **Echo cancelling**, so it can hear you over its own music. A simpler version without it combines both microphones
  instead. See [which file to use](#which-file).
- **Four faces**, each with its own music, alarm, timer and voice screens: Bedside radio, Digital watch, Old desktop
  and Sunset drive. Switch between them, or invert any of them, in Home Assistant.
- **Battery saver:** with a nearly empty battery and no power, the clock sleeps and its time chip wakes it for the alarm.
- **Buttons:** KEY stops the alarm (hold for a second to mute the microphone). BOOT snoozes, or talks to the assistant.
- **76 screen designs** in [`designs/`](designs/), as ideas for more faces.

![The four faces while the alarm rings](docs/images/alarm.png)

![How covers look before and after adjustment](docs/images/cover-adjustment.png)

## Set it up

You need:

- The board, and a USB-C cable.
- Home Assistant with a working voice assistant (an Assist pipeline with speech-to-text and text-to-speech).
- **ESPHome 2026.11 or later.**
- For music, Music Assistant and its Home Assistant integration.

**[Make your firmware file](https://largen-l.github.io/rlcd-alarm-clock/)** in your browser, then follow the
**[step-by-step guide](docs/INSTALL.md)** to install it with Home Assistant and ESPHome Device Builder.

If you already know ESPHome:

1. [Make your firmware file](https://largen-l.github.io/rlcd-alarm-clock/) in the browser, or run `python3 firmware/build.py`. [Why there is a build step](#why-is-there-a-build-step)
2. Put [the one you want](#which-file) in your ESPHome folder, and the entries from
   [`secrets.example.yaml`](firmware/secrets.example.yaml) in your `secrets.yaml`.
3. In `substitutions`, set your time zone, Home Assistant address and Music Assistant player.
4. Install it over USB the first time, then add it in Home Assistant.
5. Press **Test Alarm** and make sure it is loud enough before you rely on it.

The board warms its own temperature sensor. Change **Temperature Correction** in Home Assistant until it matches another
thermometer. A case makes it read higher.

The screen uses Fahrenheit, a 12-hour clock and month-day dates. There is no setting for these yet; you would change
the `display` part.

### Which file?

| File | Use it for |
|---|---|
| `rlcd-alarm-clock.yaml` | Echo cancelling: "Alexa" over music. Needs more memory and processor time, and depends on a young component. **It uses calls that ESPHome plans to remove in 2027.5.** |
| `rlcd-alarm-clock-simple.yaml` | No echo cancelling. Fewer parts that can break. |

Volume and alarm loudness are set to match between the two.

### If you put it in a case

- The microphones are along the top edge. Give each one its own hole, 2 to 3 mm wide.
- Fix the speaker firmly against its own opening, with foam around its rim. A loose speaker buzzes on low notes and
  makes it harder for the clock to hear you.
- Leave vents, and expect weaker Wi-Fi. Below about -75 dBm, music may cut out.

### Home Assistant files

Paste each automation into a new automation (**Edit in YAML**), and the dashboard into a new dashboard
(**Raw configuration editor**).

| File | What it adds |
|---|---|
| [`alarm-voice-automation.yaml`](homeassistant/alarm-voice-automation.yaml) | "Wake me at 6:30", "cancel the 6:30 alarm", "skip my next alarm", "when is my alarm" |
| [`volume-voice-automation.yaml`](homeassistant/volume-voice-automation.yaml) | "Volume 5", "louder" |
| [`spotify-voice-automation.yaml`](homeassistant/spotify-voice-automation.yaml) | "Play … on Spotify", using a Music Assistant user named exactly `spotify` that can only use that source |
| [`dashboard.yaml`](homeassistant/dashboard.yaml) | A small dashboard for the alarm and music |

**Check the entity names.** Yours may differ, especially if the clock was assigned to an area. These files assume
`media_player.bedroom_alarm_clock` is the ESPHome player and `media_player.bedroom_alarm_clock_2` is the Music
Assistant one. The spoken replies vary, but always say which alarm changed and what is still set.

[`music-assistant/speaker-eq.txt`](music-assistant/speaker-eq.txt) is an equaliser setting measured on one clock's
small speaker, and [`speaker-eq-in-case.txt`](music-assistant/speaker-eq-in-case.txt) is the same with one booming note
turned down for one 3D printed case. Load either in Music Assistant's equaliser. Yours will differ.

## Why is there a build step?

The clock began as [Jorgen Steen's ESPHome configuration](https://github.com/JorgenSteen/waveshare_esp_rlcd) for this
board, and about a fifth of the finished file still matches it. That project has no licence, so this one does not
redistribute it. `build.py`, or the [firmware page](https://largen-l.github.io/rlcd-alarm-clock/), downloads his file from his repository, at a fixed version, checks it, and applies the
changes in `changes.rcs` and `changes-simple.rcs`, which hold line numbers and the lines this
project adds. A few of his short lines appear there too, because they moved. If he adds an open licence,
the finished file can go straight in here.

To change the firmware, edit a built file, then run `firmware/make_changes.py UPSTREAM.yaml EDITED.yaml changes.rcs`
(or `changes-simple.rcs`).

## Licence and sources

This project's own files are under the [MIT licence](LICENSE), as far as copyright applies to AI-made work.
Everything it uses or drew on is listed in [THIRD_PARTY.md](THIRD_PARTY.md). See [HARDWARE.md](HARDWARE.md) for the
parts of the board that are used and what is left over.

This is an unofficial hobby project. It is not affiliated with Waveshare, Home Assistant, ESPHome, Music Assistant,
Spotify, Anthropic or Amazon. "Alexa" is Amazon's trademark; the clock uses it only as a word that wakes it, never
contacts Amazon, and you can switch to "Okay Nabu" or "Hey Jarvis" in the `micro_wake_word` part.
