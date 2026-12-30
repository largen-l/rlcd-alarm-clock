# Install with Home Assistant and ESPHome Device Builder

No coding needed. Allow about an hour the first time, much of it waiting for the first build.

Button names are from ESPHome Device Builder 1.30 (December 2026). Other versions may word them a little differently.

**You need:**

- The [Waveshare ESP32-S3-RLCD-4.2](https://docs.waveshare.com/ESP32-S3-RLCD-4.2) and a USB-C cable that carries data, not only power.
- Home Assistant OS. On Home Assistant Container, or a slow server, use the
  [desktop version of the builder](https://esphome.io/install/) on a computer and start at step 2.
- A computer with [Python](https://www.python.org/downloads/) 3.8 or later, and Chrome or Edge.
- A 2.4 GHz Wi-Fi network. The board cannot use 5 GHz.

## 1. Install ESPHome Device Builder

1. In Home Assistant, go to **Settings > Apps > Install App**. Older versions call these add-ons.
2. Find **ESPHome Device Builder** and choose **Install**, then **Start**, then **Open Web UI**.

If you already have it, update it. The clock needs ESPHome **2026.11 or later**.

## 2. Make the firmware file

1. On this project's GitHub page, choose **Code > Download ZIP** and unpack it on your computer.
2. Open a terminal in the unpacked folder and run:
   ```
   python3 firmware/build.py
   ```
   On Windows, use `py firmware\build.py`.
3. Two files appear in the `firmware` folder. Pick one:
   - `rlcd-alarm-clock.yaml` hears you over its own music.
   - `rlcd-alarm-clock-simple.yaml` has no echo cancelling and fewer parts that can break.

[Why this step exists](../README.md#why-is-there-a-build-step)

## 3. Add your passwords

1. In the builder, open **Secrets**.
2. Add these four entries. If `wifi_ssid` and `wifi_password` are already there, keep them.

   | Name | Value |
   |---|---|
   | `wifi_ssid` | Your 2.4 GHz network's name |
   | `wifi_password` | Its password |
   | `bedroom_alarm_clock__encryption_key` | A new random key, from the command below |
   | `bedroom_alarm_clock__ap_password` | Any password of 8 or more characters. It protects the clock's own hotspot, which appears if it cannot reach your Wi-Fi. |

   To make the key, run this on your computer and copy the line it prints (on Windows, start with `py` instead of `python3`):
   ```
   python3 -c "import base64, os; print(base64.b64encode(os.urandom(32)).decode())"
   ```
3. Save.

## 4. Add the clock to the builder

1. Choose **Create device**, open **Advanced set up options**, and choose **Import from file**.
2. Pick the file from step 2.
3. Open the new device's editor and find `substitutions:`. Change these two lines, then **Save**:
   - `timezone`: yours, such as `"America/New_York"`.
     [List of names](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones)
   - `ha_url`: the address you use for Home Assistant at home, such as `"http://homeassistant.local:8123"`.

Leave `music_player` for step 7.

## 5. Install it over USB

The first install must be over USB.

1. Plug the board into your computer.
2. Choose **Install**, then **Plug into this computer**.
3. If a new tab opens, that is normal: it is the USB installer. Let your browser open it.
4. Wait for the build. The first one downloads a lot and can take a long time on a small server.
5. When the browser asks, pick the board's serial port and let it finish.

The screen then shows a clock. If it stays blank for a minute, unplug the board and plug it back in.

**If the board isn't found:** remove the battery and unplug the USB cable. Hold **BOOT** while you plug the cable back
in, let go, and try again. After installing this way, unplug it and plug it in once more to start the clock.

## 6. Add it to Home Assistant

1. Go to **Settings > Devices & services**. The clock should be under **Discovered**. Add it.
   If it isn't there, choose **Add integration > ESPHome** and enter `bedroom-alarm-clock.local` or its IP address.
2. If it asks for an encryption key, paste the one from step 3.
3. Follow the voice assistant setup if Home Assistant offers it. The clock needs an Assist pipeline with
   speech-to-text and text-to-speech.
4. Open the clock's page and set **Alarm Time**, **Alarm Days** and **Clock Style**.
5. Press **Test Alarm** and check that it is loud enough. Keep a second alarm until you trust it.

## 7. Optional: music

1. Add the clock as a player in Music Assistant, and make sure Music Assistant's integration is in Home Assistant.
2. In Home Assistant, go to **Settings > Devices & services > Entities** and find the Music Assistant player for the
   clock. It is often `media_player.bedroom_alarm_clock_2`.
3. If yours is different, put it in `music_player` in the builder, **Save**, and choose
   **Install > On the network**.

## 8. Optional: voice commands and dashboard

For each automation file in [`homeassistant/`](../homeassistant/):

1. Go to **Settings > Automations & scenes > Create automation > Create new automation**.
2. Open the **⋮** menu, choose **Edit in YAML**, replace everything with the file's contents and save.

For `dashboard.yaml`, make a new empty dashboard, open its **Raw configuration editor**, and paste the file in.

If something doesn't respond, compare the entity names in the file with the ones on the clock's page. The Spotify file
also needs a Music Assistant user named exactly `spotify` that can only use Spotify.

## Update it later

1. Download this project again and repeat step 2.
2. Copy your own `substitutions` values into the new file.
3. In the builder, replace the old configuration with it, **Save**, and choose **Install > On the network**.

Your alarms and settings are kept.

## If something goes wrong

| Problem | Try |
|---|---|
| `Secret ... not defined` | Check the four names in step 3 for typing mistakes. |
| `Your ESPHome version is too old` | Update ESPHome Device Builder. |
| The build stops, or the server freezes | The server may be short of memory. Use the [desktop version](https://esphome.io/install/) instead. |
| The time is wrong | Check `timezone`. |
| The clock never joins the Wi-Fi | Check the name and password, and that the network is 2.4 GHz. |
| No album covers, or no song names | Check `music_player`. |
| Music cuts out | Check **Clock WiFi Signal**. Below about -75 dBm, move the clock or the router. |
| Something else | In the builder, open **Logs** for the clock and read the red lines. |
