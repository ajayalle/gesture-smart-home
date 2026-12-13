# Offline Gesture-Controlled Smart Home

A team Design Engineering prototype that combines computer vision and embedded control for three relay channels, without an internet or cloud dependency at runtime.

**Stack:** Python · OpenCV · MediaPipe Hands · PySerial · Raspberry Pi 5 · Arduino Uno · IRremote

## Architecture

```mermaid
flowchart LR
  Camera[USB webcam] --> Pi[Raspberry Pi: OpenCV + MediaPipe]
  Pi -->|9600 baud USB serial| Uno[Arduino Uno]
  IR[IR remote + receiver] --> Uno
  Switches[Manual buttons] --> Uno
  Uno --> Relays[Three relay outputs]
```

## Features

- Five fingers held continuously for over two seconds unlock gesture mode for ten seconds.
- Six commands control three relay outputs; duplicate commands are suppressed until the gesture changes, disappears or the mode resets.
- IR remote and manual switches provide additional control paths. IR commands 1–3 toggle relay outputs; all-off clears all three.
- Local camera processing, no cloud calls.

| Fingers | Serial byte | Action |
|---:|---|---|
| 5 | `1` | Relay 1 on |
| 0 | `0` | Relay 1 off |
| 1 | `2` | Relay 2 on |
| 2 | `3` | Relay 2 off |
| 3 | `4` | Relay 3 on |
| 4 | `5` | Relay 3 off |

## Hardware and setup

- Raspberry Pi 5, USB webcam, Arduino Uno, IR receiver/remote, three momentary buttons and three suitable low-voltage relay channels or LEDs.
- Arduino pins from report: relays D7/D8/D9; switches D2/D3/D4 (internal pull-ups, switch to GND); IR receiver D11. Use the receiver's specified supply and pinout. Connect Pi and Uno using a USB data cable; do not directly connect incompatible voltage-level UART pins.
- The original sketch assumes active-high relay inputs. Validate polarity and startup behavior with LEDs or a low-voltage load first. Do not connect mains appliances without appropriately rated isolation and qualified electrical supervision.
- Install the IRremote 4.x library in Arduino IDE, open `firmware/controller/controller.ino`, choose Arduino Uno, compile and upload. IR codes are specific to the remote in the report; adjust for your remote.
- On a Pi with desktop GUI, choose a Python environment compatible with the legacy MediaPipe Hands API. The supplied version is a candidate, not a verified Raspberry Pi build; check wheel availability for your OS/Python/architecture. A display is required by the OpenCV preview.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py --port /dev/ttyACM0 --camera 0
```

Use the actual serial device path. Grant appropriate serial device access (e.g. the OS dialout group). Press Escape to quit. Package installation may require internet; operation is offline.

## Testing

```bash
python -m unittest discover -s tests -v
```

Four state-machine tests passed locally. Python syntax checks passed. Camera, Pi dependency installation, Arduino compilation, IR decoding, relay hardware and timing have not been verified here. Test with low-voltage loads only.

## Limitations and changes from the report

The PDF had broken Python indentation, an invalid `Media-Pipe` import and an incomplete Arduino include. These were reconstructed. The gesture timer uses monotonic time, expires even when no hand is detected and requires a continuous activation hold. A single hand is selected to avoid conflicting commands. The original thumb rule depends on hand orientation and lighting; this is not a trained custom gesture classifier. Manual switches are processed before serial and IR in the report sketch, so a serial command can overwrite a manual change in the same loop. This package does not claim a strict manual-priority arbitration guarantee. See [attribution](docs/ATTRIBUTION.md).
