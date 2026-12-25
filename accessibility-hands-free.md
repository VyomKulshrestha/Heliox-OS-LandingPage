# Hands-free computer control, and where it still needs hands

> You can ask Heliox OS for things by voice and move around with gestures. Risky steps then stop at a card that your voice cannot approve. Read this page before you rely on it.

Status: **Works with limits; not certified**

## What Heliox does

- Takes a spoken request for anything you could type, and answers out loud.
- Runs steps that need no approval straight away, such as reading files, checking the system, reminders, timers and quick answers.
- Lets you deny a card, stop a task or correct it by voice.
- Lets you say which file you mean when a request fits several. That answer never approves a step.
- Moves the pointer with your index finger and clicks with a pinch, if you turn on gesture cursor control. An open palm leaves that mode.
- Reads a coarse gaze region as a hint. Gaze cannot approve or start anything by itself.
- Keeps the keyboard, the pointer and the Stop button working whichever input you use.

## How do I approve a risky step without hands?

You cannot do it by voice. In v0.18.0 a card can be answered in these ways:

| Way | Approve | Deny | Conditions |
| --- | --- | --- | --- |
| Voice | No. A spoken "yes" approves nothing; Heliox points you to the card. | Yes. Say "no" or "deny". | Works for any pending card. |
| Pointer | Yes | Yes | Click Approve or Deny in the window. |
| Keyboard | Yes | Yes | Move to the button with Tab and press Enter or Space. Escape denies. |
| Camera gesture | Yes: thumbs-up, or an open palm pushed toward the camera | Yes: thumbs-down, or a palm pulled back | Gestures must be turned on. To approve, the card must have been on screen in the Command tab for at least one second, and your hand must leave the camera's view and come back after the card appears. Only the ticked steps are approved. |

A gesture answers a card raised by a spoken request in the same way as any other card. It needs a working camera and a hand you can raise and shape. Its accuracy has not been established across people, cameras and lighting. If you cannot use a pointer, a keyboard or those hand shapes, Heliox OS cannot be your whole solution: tasks with a risky step will stop at the card. Some requests are refused by voice outright: administrator steps, system schedules, writes the system would run by itself, and local network addresses.

## Worked examples

The sentences on the card are the ones v0.18.0 builds for these steps.

### All by voice

You ask: "What did I download today?"

Heliox lists the files out loud. Nothing changes on the computer, so there is no card.

### Stops at a card

You ask: "Delete the drafts folder in launch."

Heliox shows:

- Delete the folder drafts in launch (14 files, 2.3 GB).

Heliox reads the step aloud and ends with "Press Approve on the screen to go ahead." Saying "no" denies it. Saying "yes" does nothing.

## Typical flow

1. Turn on only the inputs that help you.
2. Try a request that changes nothing first.
3. Practise answering a card with the way you will really use.
4. Keep a second way to stop: the keyboard, the pointer or another person.

## Safety boundary

Camera and microphone features are off until you turn them on. Voice, gesture and gaze never raise what Heliox is allowed to do. An open palm or the word "stop" stops a task.

## Known limitations

Heliox OS is not certified assistive technology and has not been tested with people who depend on it. Do not make it your only way to use a computer, and do not use it where a mistake could hurt someone. Speech recognition depends on the microphone, the room and the speaker. If it stops twice within a day it stays off until you press "Try again", so keep a second way to ask.

## Related pages

Next: [what you can say to Heliox](https://www.helioxos.dev/voice-control.md), [how gestures and gaze work](https://www.helioxos.dev/gesture-gaze-control.md), [what the approval card shows](https://www.helioxos.dev/ai-agent-approval-and-undo.md) and [what is refused](https://www.helioxos.dev/whitepaper.html.md). The [selection study](https://www.helioxos.dev/proof.html#coadaptation) has results from simulated people only.

## Verify the implementation

- [Machine-readable capability catalog](https://www.helioxos.dev/capabilities.json)
- [Evidence and limitations](https://www.helioxos.dev/proof.md)
- [Source repository](https://github.com/VyomKulshrestha/Heliox-OS)

Heliox OS is MIT-licensed. [Download the current release](https://github.com/VyomKulshrestha/Heliox-OS/releases).
