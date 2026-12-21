# LineageOS 24.0 for Galaxy Tab A 10.5 (2018) LTE – SM-T595 (gta2xllte)

Unofficial LineageOS 24.0 (Android 17) build for the **LTE model SM-T595**, with working mobile data and voice calls.

Built with the help of an AI assistant (Claude), on top of the gta2xlwifi device tree and kernel by **UDPSendToFailed**.

## XDA thread

https://xdaforums.com/t/rom-unofficial-17-lineageos-24-0-64-bit-for-galaxy-tab-a-10-5-2018-sm-t595.4813763/

## Download

Latest builds are in [Releases](https://github.com/thedreamer91/SM-T595-LTE/releases). Each zip comes with a `.sha256` file.

## Features

- LTE/3G mobile data and voice calls (Qualcomm RIL from the Fairphone 3, same SDM450/msm8953 platform)
- In-call audio on the speaker amps: speakerphone uses all 4 speakers, "earpiece mode" uses only the two top speakers (camera side)
- GNSS with XTRA assistance
- Vibration (DC motor on gpio128), with short haptic pulses stretched to 60 ms so keyboard and touch feedback are felt
- SELinux enforcing, signed with private release keys
- Reports as SM-T595 with the stock T595XXU4CVG4 build fingerprint

## Known issues

- USB debugging over cable doesn't work (wireless debugging does)
- Quick Share doesn't work yet
- Play Integrity fails (bootloader unlocked); apps that require it, such as Google Wallet, may not work
- Non-emergency calls are refused for the first ~2 minutes after boot (the modem isn't ready yet and calls would get stuck)
- Emergency calls have **not** been tested: don't rely on this device for them

## Install

1. **Only for SM-T595.** Use at your own risk.
2. Boot into Lineage recovery and flash the zip. Recovery may warn about the signature: this is expected.
3. **Factory reset** when coming from any other build (different signing keys).
   Builds from ril15 onwards share the same keys and can be updated without a wipe.

## Sources

- Kernel: https://github.com/thedreamer91/android_kernel_samsung_gta2xlwifi/tree/lineage-24.0-gta2xllte
- Device tree: https://github.com/thedreamer91/android_device_samsung_gta2xlwifi/tree/lineage-24.0-gta2xllte
- Framework patches needed for the build are in the device tree, under `patches/`

## Credits

- UDPSendToFailed for the gta2xlwifi device tree, kernel and SM-T590 builds
- The LineageOS team
