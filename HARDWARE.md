# The board

[Waveshare ESP32-S3-RLCD-4.2](https://docs.waveshare.com/ESP32-S3-RLCD-4.2): ESP32-S3, 16 MB flash, 8 MB PSRAM.

## In use

| Part | Pins |
|---|---|
| Screen, ST7305 | SPI 11, 12; CS 40, DC 5, reset 41 |
| Speaker, ES8311 | I2S 8, 9, 45, 16; amplifier 46 |
| Microphones, ES7210 | I2S 10 |
| Copy of the speaker sound for echo cancelling, through the ES7210 | I2S 10 |
| Temperature and humidity, SHTC3 | I2C 13, 14 |
| Time chip, PCF85063, and its alarm | I2C 13, 14; alarm signal 15 |
| Battery voltage | 4 |
| BOOT and KEY buttons | 0, 18 |

## Not in use yet

| Part | Pins | Ideas |
|---|---|---|
| Bluetooth LE | in the chip | Read Bluetooth thermometers, or tell which room a phone is in. It shares memory and radio time with audio, so it needs testing. |
| microSD slot | 38 clock, 21 command, 39 data | Alarm sounds or white noise that play without a network. ESPHome has no ready-made way to do this, so it needs custom code. |
| Screen refresh signal | 6 | Smoother animation. A clock does not need it. |
| Expansion header | 17, serial 43 and 44, I2C 13 and 14, and others | A light sensor, motion sensor, presence radar, extra button or front light. |
| PWR button | hardware only | Turns the board on and off. No firmware pin is known. |
| Charge and warning lights | hardware only | No firmware pin is known. |

The ES7210 sends four inputs in turn: 0 is the first microphone, 1 the copy of the speaker sound, 2 the second
microphone. The echo cancelling version uses inputs 0 and 1, and the simple version uses both microphones.

The time chip takes only a **rechargeable** RTC battery with a PH1.0 plug. The holder takes one 18650 cell.

The firmware cannot tell directly whether the board is plugged in, so it judges that from the battery voltage.
