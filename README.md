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
- Vendor blobs: https://github.com/thedreamer91/proprietary_vendor_samsung/tree/lineage-24.0-gta2xllte

## Building

Sync the gta2xl LineageOS 24.0 manifest (LineageOS plus UDPSendToFailed's forks of art, frameworks/base, the msm8953 audio/display HALs, bt and Updater) and add this local manifest as `.repo/local_manifests/gta2xllte.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<manifest>
  <remote name="thedreamer91" fetch="https://github.com/thedreamer91" />
  <project path="device/samsung/gta2xlwifi" name="android_device_samsung_gta2xlwifi" remote="thedreamer91" revision="lineage-24.0-gta2xllte" />
  <project path="kernel/samsung/gta2xlwifi" name="android_kernel_samsung_gta2xlwifi" remote="thedreamer91" revision="lineage-24.0-gta2xllte" />
  <project path="vendor/samsung" name="proprietary_vendor_samsung" remote="thedreamer91" revision="lineage-24.0-gta2xllte" />
</manifest>
```

Then:

```
repo init -u https://github.com/UDPSendToFailed/android.git -b lineage-24.0 --git-lfs
repo sync
cd frameworks/opt/telephony && git am ../../../device/samsung/gta2xlwifi/patches/frameworks/opt/telephony/*.patch && cd -
source build/envsetup.sh
brunch lineage_gta2xlwifi-cp2a-userdebug
```

The release builds are signed with private keys that are not published, so your own build will use different keys (clean install needed when switching).

## Credits

- UDPSendToFailed for the gta2xlwifi device tree, kernel and SM-T590 builds
- The LineageOS team

## OTA updates

From the first build that includes it, the ROM's Updater app (Settings → System →
Updates) checks `ota/gta2xllte.json` in this repository for new builds.

To publish a build as an OTA update:

1. Create the GitHub release and upload the zip, unchanged, as a release asset.
2. Add it to the list: `python3 tools/mkota.py <zip> <release-tag>`
   (for example `python3 tools/mkota.py lineage-24.0-20261223-UNOFFICIAL-ril19g-gta2xllte.zip ril19g-20261223`).
   The script reads the build time from the zip, so it must be the exact file you uploaded.
3. Commit and push `ota/gta2xllte.json`.

The Updater only offers builds newer than the installed one, of the same type
(UNOFFICIAL), and checks the download against the SHA-256 in the list.

