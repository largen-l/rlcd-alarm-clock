# Sources and notices

Nothing in the first two tables is copied into this repository, apart from a few short lines of the starting point that
moved within the file. `build.py` and ESPHome download the rest when you build.

## The starting point

| Project | Licence | How it is used |
|---|---|---|
| [JorgenSteen/waveshare_esp_rlcd](https://github.com/JorgenSteen/waveshare_esp_rlcd), `esp-ws-disp-voice.yaml` at `0dcfb94` | **None stated** | The base configuration. Downloaded from the author's repository by `build.py`, never redistributed here. This is the one part that is not open source. |

## Fetched when the firmware is built

| Project | Licence | How it is used |
|---|---|---|
| [ESPHome](https://github.com/esphome/esphome) | MIT (Python), GPL-3.0 (C++ runtime) | Builds and runs the firmware. If you share a compiled binary, the GPL's terms apply to it. |
| [ESP-IDF](https://github.com/espressif/esp-idf) | Apache-2.0 | Chip framework |
| [ESPHome-ST7305-RLCD](https://github.com/kylehase/ESPHome-ST7305-RLCD) by kylehase | Apache-2.0 | Screen driver |
| [esphome-aec](https://github.com/MichalZaniewicz/esphome-aec) by Michal Zaniewicz, a version of the one by matt123p, at `3b16740` | MIT | Echo cancelling. Not used by the simple version. |
| [SpeexDSP](https://github.com/xiph/speexdsp) and Kiss FFT, inside esphome-aec | BSD-3-Clause | The echo cancelling itself |
| [ESP-DSP](https://github.com/espressif/esp-dsp) | Apache-2.0 | Fast maths for the echo canceller |
| [micro-wake-word-models](https://github.com/esphome/micro-wake-word-models) | Apache-2.0 | "Alexa" and voice activity models |
| [microWakeWord](https://github.com/kahrendt/microWakeWord) by Kevin Ahrendt | Apache-2.0 | "Stop" model |
| [Home Assistant Voice Preview Edition Sounds](https://github.com/esphome/home-assistant-voice-pe/tree/dev/sounds), © 2024 Clayton Charles Tapp | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | The wake sound, unchanged |
| [Inter](https://github.com/rsms/inter) by Rasmus Andersson | OFL-1.1 | Text |
| [DSEG](https://github.com/keshikan/DSEG) by keshikan | OFL-1.1 | Seven-segment digits |
| [Unbounded](https://github.com/w3f/unbounded), [VT323](https://github.com/google/fonts/tree/main/ofl/vt323) and [Silkscreen](https://github.com/googlefonts/silkscreen) | OFL-1.1 | Sunset drive and Old desktop faces |
| [Material Design Icons](https://github.com/Templarian/MaterialDesign-Webfont) by Pictogrammers | Apache-2.0 | Icons |

## Used for reference

| Project | Licence | What was taken from it |
|---|---|---|
| [esphome-waveshare-esp32-s3-audio-va](https://github.com/MichalZaniewicz/esphome-waveshare-esp32-s3-audio-va), © 2026 Michał Zaniewicz | MIT | The starting values for the echo canceller and the speed settings it needs, about 27 lines. [Its licence](licenses/esphome-waveshare-esp32-s3-audio-va.txt) |
| [waveshareteam/ESP32-S3-RLCD-4.2](https://github.com/waveshareteam/ESP32-S3-RLCD-4.2) | Apache-2.0 | Pin numbers in HARDWARE.md |

## Clock faces that inspired some of the designs

These looks are new drawings by Claude. No code or artwork was copied.

| Project | Licence | Looks |
|---|---|---|
| [sqfmi/Watchy](https://github.com/sqfmi/Watchy) | MIT | Command prompt, Old desktop, Falling blocks, Star horizon |
| [Norulab/pebble-collection](https://github.com/Norulab/pebble-collection) | MIT | Race number, Neon, Day and night ring, Clockwork, Fan gauge, Flip dots, Departures, Oscilloscope, Sunset drive, Desert caravan, Iceberg, Week line |
| [fatihak/InkyPi](https://github.com/fatihak/InkyPi) | GPL-3.0 | Gradient sweep, Horizon dial, Word clock |

`designs/screens/` shows text drawn in many open fonts. `designs/get_fonts.py` lists them and downloads them from
[Fontsource](https://github.com/fontsource/fontsource); the font files are not in this repository. All are OFL-1.1,
except Special Elite and Ultra, which are Apache-2.0. `gallery.html` loads Rubik (OFL-1.1) from Google Fonts.
`sample-cover.jpg` and the covers in the comparison picture were drawn by Claude and are not real albums.

## Not open source, and optional

Spotify is a paid service with its own terms. The clock works without it.
