---
name: android-browser-automation
description: Connect an Android device over USB, check Lusor phone-cli readiness, open Chrome and a URL, and inspect the visible UI.
---

# Android Browser Automation

Use this skill to perform a basic, human-supervised browser launch test on a real Android phone with `phone-cli`.

## Requirements

- A Windows, macOS, or Linux computer with Node.js/npm available.
- A real Android phone connected by USB.
- USB debugging enabled and the computer authorized on the phone.
- Android platform-tools (ADB) installed.
- `npx phone-cli` available.

## Windows setup

Open Command Prompt in the folder containing `adb.exe` (for example, the Android `platform-tools` folder).

For the current Command Prompt session, add that folder to PATH and set writable temporary folders if needed:

```bat
set PATH=%CD%;%PATH%
set TEMP=C:\ADBTemp2
set TMP=C:\ADBTemp2
```

Create the temporary folder first if it does not exist:

```bat
mkdir C:\ADBTemp2
```

These environment changes apply only to the current Command Prompt window. Repeat them in a new window as needed.

## Procedure

### 1. Confirm ADB can see the phone

```bat
adb start-server
adb devices
```

Expected result: the phone's serial number appears with the status `device`. If it says `unauthorized`, unlock the phone and accept the USB debugging authorization prompt.

### 2. Check Lusor phone-cli device detection

```bat
npx phone-cli devices
```

Expected result: an Android device is listed as connected over USB.

### 3. Run the Android readiness check

```bat
npx phone-cli doctor android
```

Expected result: Android device detection succeeds and the tool reports that the Android local driver is ready. Optional OCR model setup may be unavailable; this does not necessarily prevent basic accessibility-tree and visual-box reading.

### 4. Capture the current screen

```bat
npx phone-cli snapshot -d YOUR_DEVICE_SERIAL
```

Replace `YOUR_DEVICE_SERIAL` with the serial shown by `adb devices`.

### 5. Open Chrome

```bat
npx phone-cli open chrome
```

Expected result: the command reports that Chrome was opened.

### 6. Open a test website

```bat
npx phone-cli open https://example.com
```

Expected result: the command reports that it opened the URL. Confirm the visible result on the phone; a successful command response alone does not prove that page content has finished loading.

### 7. Read the visible UI

```bat
npx phone-cli read --device YOUR_DEVICE_SERIAL --read hybrid --format markdown
```

This requests a hybrid reading of the current screen and formats the result as Markdown. The output may include accessibility elements and visual targets. A page's actual text is only verified if it appears in the returned output.

## Interaction reference

To inspect available tap syntax:

```bat
npx phone-cli tap --help
```

The CLI supports element references, coordinates, and text/description/resource selectors. Use references from a fresh screen read and its matching sequence number; do not reuse stale element references after the screen changes.

**Important:** A tap action must be tested and its result checked on the device before documenting it as successful. The initial test recorded for this skill did not independently verify a tap interaction.

## Troubleshooting

- **`adb` is not recognized:** run Command Prompt from the platform-tools folder and execute `set PATH=%CD%;%PATH%`.
- **ADB reports `unauthorized`:** unlock the phone and accept the USB debugging prompt, then run `adb devices` again.
- **Temporary-file or permission errors on Windows:** create a writable folder such as `C:\ADBTemp2`, then set `TEMP` and `TMP` to it in the same Command Prompt session.
- **The phone does not appear:** check the USB cable, USB connection mode, USB debugging setting, and device authorization.
- **A screen read shows the notification shade or another app:** close the shade or return to Chrome, take a fresh snapshot/read, and use only current element references.

## Verification notes

The initial test on a Samsung Android device verified:
- ADB device detection and authorization.
- `phone-cli devices`.
- `phone-cli doctor android` reporting the Android local driver ready.
- `phone-cli snapshot`.
- Opening Chrome.
- Issuing a command to open `https://example.com`.
- Hybrid UI reading returning accessibility elements and visual targets.

The test did **not** establish that the website's page text was extracted, nor did it independently establish that a tap action succeeded. Re-test those behaviors before expanding this skill's claims.

## Safety

Use a test URL and a device/account you are authorized to operate. Avoid automating private messages, payment flows, account changes, or other sensitive actions as part of a basic connectivity test.
