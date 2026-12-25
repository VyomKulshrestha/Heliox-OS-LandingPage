# Choose which apps an AI assistant may read

> An assistant that helps on your desktop can see which window is in front, and sometimes what is in it. Heliox OS asks you first which apps it may read by itself.

Updated: 2026-12-25. Describes Heliox OS v0.18.0.

Heliox OS is the desktop agent at helioxos.dev and VyomKulshrestha/Heliox-OS. It is a separate project from Heliox IDE and is unrelated to heliox helium-oxygen medical gas.

## What should you ask of any assistant that reads your screen?

- Which apps does it read, and when?
- Where does what it reads go?
- Does it skip password fields and password managers?
- Can you see and delete what it kept?

## Which apps may Heliox OS read by itself?

You choose. Setup asks "Which apps may Heliox read?" with nothing preselected: "Every app except these", "Only these apps" or "None for now". On a new install Heliox reads no app by itself before you answer.

| Answer | What it means |
| --- | --- |
| Every app except these | Any app in front, except the ones you list |
| Only these apps | Nothing from an app that is not on your list |
| None for now | No app |

Settings, Live companion changes the answer. It holds for the [live companion](https://www.helioxos.dev/live-companion.md), screen awareness, the activity timeline, clipboard history, supervision and what the model is told about the app in front.

## What is never read?

After any answer, Heliox never reads password fields, password managers or what is in its own window. It reads nothing from an app it cannot name.

## Where does it go?

Once your choice allows it, the name and title of the window in front go with your request to the model you chose: to the provider with a cloud model. With a model on your computer they stay there, unless a cloud provider you also set answers in its place.

What the live companion reads in a text field is not logged or stored, and by default a cloud model does not get it. The [privacy policy](https://www.helioxos.dev/privacy.html#which-apps) names the setting that changes this.

## Does the choice stop Heliox from doing what I ask?

No. Heliox still does what you ask. "Close this window" and "what app am I in?" work after any answer, because it looks once, for that request alone. A step you ask for in an app is not governed by the choice.

## Can the choice change without me?

A change made in Heliox that lets it read more waits for your approval in the window, also when it was asked for by voice. Every change is recorded and shown in Settings, Your data, including an edit of the settings file.

## Limits

- On Linux with Wayland, the live companion and supervision do not read the screen. On X11 they read it only while every window on it is one Heliox may read, and not at all with "Only these apps".
- A task you ask for can still read the whole screen on Wayland.
- Choosing to read less deletes nothing. Names recorded earlier stay until you clear them in Your data.
- An install updated from 0.17 keeps "Every app except these", with the list it had, until you change it.

## Related pages

[Privacy policy](https://www.helioxos.dev/privacy.html.md) lists what Heliox keeps. [Is Heliox OS safe?](https://www.helioxos.dev/whitepaper.html.md) covers what is refused.
