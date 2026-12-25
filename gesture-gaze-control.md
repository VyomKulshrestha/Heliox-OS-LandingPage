# Gesture and gaze control for your computer

> The camera pipeline derives hand gestures and a coarse gaze region on the user's device. It combines temporal and spatial checks to reduce face-driven and single-frame false positives.

Status: **Implemented; calibration required**

## What Heliox does

- Tracks hand landmarks and uses depth-aware geometry for supported gesture labels.
- Requires stable evidence across frames before emitting consequential gesture events.
- Rejects candidates without a valid hand and applies face-exclusion checks.
- Publishes only a coarse gaze label and confidence; camera frames are not sent to Heliox's daemon.

## Worked examples

The sentences on the card are the ones v0.18.0 builds for these steps.

### Approve a card by gesture

You ask: "Delete the drafts folder in launch."

Heliox shows:

- Delete the folder drafts in launch (14 files, 2.3 GB).

Lower your hand out of view, then raise a thumbs-up, and the ticked step runs. If your hand was already up when the card appeared, Heliox says "Lower your hand out of view, then raise it to approve by gesture."

### A gesture that is refused

You ask: "A thumbs-up while another tab is open."

Heliox shows:

- Open the Command tab to approve. Gestures can approve only a dialog you have had time to see.

Nothing is approved. The card must be on screen for at least one second first.

## Built-in meanings

Open palm stops the current task. Thumbs-up and a palm pushed forward approve. Thumbs-down and a palm pulled back deny. Every other gesture does nothing until you bind it in Settings.

## Moving the pointer

Gesture cursor control is a separate switch, off by default. Your index finger moves the pointer, a pinch clicks and an open palm leaves the mode. Other gestures wait while it is on.

## How false triggers are reduced

A gesture must hold for five frames in a row, with a wait of 1.2 seconds between triggers. A check that a real hand is present can only reject a gesture, never create one.

## Typical flow

1. Start the camera and confirm the preview.
2. Allow the model to acquire a hand or face.
3. Hold a supported gesture long enough for temporal confirmation.
4. Use a non-camera control to stop or approve when required.

## Safety boundary

A gesture can approve only the ticked steps of a card you have had on screen for at least a second. Gaze cannot approve or start anything by itself. Camera frames are processed on your computer and are not sent to Heliox's daemon.

## Known limitations

Lighting, camera placement, occlusion, skin visibility, motion blur, and model availability affect accuracy. Software tests do not prove performance on a user's physical camera.

## Related pages

Read [hands-free computer control](https://www.helioxos.dev/accessibility-hands-free.md) for which steps still need another way to approve. [Voice control](https://www.helioxos.dev/voice-control.md) covers speaking, [approval and undo](https://www.helioxos.dev/ai-agent-approval-and-undo.md) covers the card, and the [evidence page](https://www.helioxos.dev/proof.md) states what has not been measured.

## Verify the implementation

- [Machine-readable capability catalog](https://www.helioxos.dev/capabilities.json)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Source repository](https://github.com/VyomKulshrestha/Heliox-OS)

Heliox OS is MIT-licensed. [Download the current release](https://github.com/VyomKulshrestha/Heliox-OS/releases).
