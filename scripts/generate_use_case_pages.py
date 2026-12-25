"""Generate paired HTML and Markdown use-case pages for Heliox OS."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

try:
    import generate_answer_pages as answers
    import site_links
except ModuleNotFoundError:  # imported as a package by the unit tests
    from scripts import generate_answer_pages as answers, site_links

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.helioxos.dev"
SPEED_ROWS, SPEED_CONDITIONS = answers.SPEED_ROWS, answers.SPEED_CONDITIONS
VERSION = answers.VERSION

PAGES = [
    {
        "slug": "voice-control",
        "speed": True,
        "related": "For what a spoken yes can and cannot do when your hands are busy, read <a href=\"/accessibility-hands-free.html\">hands-free computer control</a>. To keep your words on your own computer, see <a href=\"/local-ai-assistant.html\">running a local model</a>. The <a href=\"/live-companion.html\">live companion</a> uses the same microphone to catch slips, and <a href=\"/ai-agent-approval-and-undo.html\">approval and undo</a> explains the card.",
        "eyebrow": "Voice-controlled desktop automation",
        "title": "Control your computer by voice",
        "lede": "Heliox can turn opt-in voice input into the same typed, permission-checked action flow used by the desktop app. It answers out loud and stops talking when you start, and approval happens in the window, never by a spoken \"yes\".",
        "meta_title": "Voice Control for Your PC with an AI Agent | Heliox OS",
        "meta_description": "Speak a task and Heliox OS plans it, answers aloud and stops when you talk. Risky steps wait for a click, so a spoken yes never approves anything. Free, MIT.",
        "facts": ["Opt-in microphone", "Stops when you speak", "A spoken yes never approves"],
        "does": [
            "Recognizes a wake phrase or an explicit listening session and converts speech to a command.",
            "Routes the command through Heliox's declared action registry and specialist agents.",
            "Keeps listening after a completed command when continuous mode remains enabled.",
            "Answers out loud as a conversation, in sentences written to be heard, and stops talking when you start.",
            "Lets a spoken request ask for anything a typed one may. A step that voice alone may not run raises a card that you approve in the window, with a click or the keyboard, or with a thumbs-up when camera gestures are on.",
            "Turns its own speech off with \"Speak aloud\" (Settings, Voice): everything stays on screen as text and no local voice is loaded.",
            "Runs Pocket or Kokoro inference in a bounded worker process that is reused for a short speech burst, then exits so heavy model libraries are not retained by the control daemon.",
            "Asks one question when your request fits several files, folders or triggers. You can say the answer, such as \"the April one\". It chooses and never approves a step.",
            "Runs speech recognition in a process of its own. A crash there costs one sentence and does not end Heliox; after a second stop within a day it stays off, Heliox says so, and typing still works.",
            "Speaks through WASAPI on Windows and goes on through the older MME interface when a device fails. Settings, Voice, \"Sound output\" lets you choose.",
            "Handles built-in commands such as undo, reminders, timers, notes, focus, to-dos, watchers, habits, and quick answers right away, in code and without planning.",
        ],
        "commands_intro": "These work by voice or in chat as written. Undo, reminders, notes, focus, setups, and routines arrived in v0.15.0; v0.16.0 added the to-do list, watchers, repeating and app reminders, good morning and good night, habits, quick answers, file and computer questions, clipboard history, and snippets. Press Ctrl+K or say \"what can I say?\" to open the command palette with every built-in command. App reminders, focus heads-ups, the activity timeline and clipboard history work only for apps you let Heliox read. In the 26 October 2026 benchmark all 91 palette examples were handled in code with zero model calls and zero actions executed; the snapshot was taken with v0.16.0 and measures the control path, not speech recognition or voice latency.",
        "commands": [
            ("Start and end the day", ["good morning", "what's my day look like", "good night"], "The date, today's reminders, your list, habit streaks to keep, and a nearly full drive or low battery; at night, focus time, finished to-dos, and tomorrow's first reminder."),
            ("Undo", ["undo that", "undo the last two tasks"], "Opens the undo preview; every undo still needs your click."),
            ("Your day", ["what did you do today", "what was I working on this morning", "where did you put my report"], "Answered in code from task receipts, the opt-in activity timeline, and undo history on this computer."),
            ("Reminders and timers", ["remind me tomorrow at 9 am to send the report", "set a timer for 10 minutes", "remind me every hour to stand up", "remind me to submit my timesheet when I open Outlook", "stop reminding me to stand up"], "Kept across restarts and spoken when due. Interval reminders skip 10 PM to 7 AM; app reminders wait for that app to come to the front."),
            ("Notes", ["note that the plumber comes Tuesday", "read my notes"], "Short notes kept on this computer."),
            ("To-do list", ["add call the bank to my list", "what's on my list", "mark call the bank as done", "clear finished items"], "Kept on this computer; open items show in the Today tab and the daily brief."),
            ("Focus", ["focus for 45 minutes", "start a pomodoro", "focus every weekday from 9 to 12", "during focus, tell me if I open YouTube", "how long did I focus this week"], "Holds reminders and the daily brief; approvals, results, errors, and answers still come through. A focus heads-up comes once per session and blocks nothing."),
            ("Setups", ["save this as my coding setup", "open my coding setup"], "Remembers which apps are open; opening a setup is an ordinary request with normal approvals."),
            ("Routines and shortcuts", ["do that every day at 9", "do that again", "when I say start work, open VS Code and Slack"], "A routine may use only the actions the original task used, and you confirm it on screen; a repeat asks for fresh approvals."),
            ("Tell me when", ["tell me when Chrome closes", "let me know when my download finishes", "tell me when my battery is full", "tell me when my computer calms down"], "Watches until it happens and tells you once. Watchers only look, never change anything, and give up after a day."),
            ("Quick answers", ["what's 15 percent of 240", "convert 5 miles to km", "how many days until Christmas", "what time is it in Tokyo", "how long until 5 pm"], "Worked out exactly on this computer; arithmetic is parsed, never run as code."),
            ("Your files and this computer", ["what did I download today", "where is my budget spreadsheet", "why is my computer slow", "how much disk space do I have"], "File questions read folder listings and file dates in your own folders and open nothing; computer questions read processor, memory, and disks. Closing anything still asks first."),
            ("Clipboard history and snippets", ["what did I copy earlier", "copy the second one back", "save that as my signature", "copy my signature"], "Clipboard history is off until you turn it on and stays in memory only. Nothing is kept from password managers or private windows, and text that looks like a password or key is never kept."),
            ("Habits", ["log a workout", "I drank a glass of water", "how many workouts this week", "what's my workout streak"], "Kept on this computer. \"I did …\" only logs habits you already track."),
            ("Helpers", ["generate a password", "flip a coin", "roll a die", "start a stopwatch"], "A generated password goes to the clipboard only and is never spoken, shown, or kept."),
            ("Settings", ["turn on the activity timeline", "turn on clipboard history", "send me a daily brief at 7 pm"], "Everyday settings only; security, gateway, approval, and model settings never change by voice."),
            ("Help", ["what can I say"], "Opens the command palette, which Ctrl+K also opens."),
        ],
        "flow": ["Enable voice and select a microphone.", "Say the wake phrase and a concrete request.", "Review any required approval.", "Hear and read the verified result."],
        "safety": "Voice is an input channel, not extra authority. A spoken request cannot elevate permissions, approve anything, or remove a deterministic safety warning. A spoken \"yes\" approves nothing and a spoken \"no\" denies. Steps that need administrator rights, create a system schedule, write somewhere the system runs by itself or reach a local network address are refused for spoken requests. Saying \"undo that\" only opens the undo preview, which still needs your click. Watchers, the computer health check, and the file finder only read; closing an app or opening a file is an ordinary request with the usual approvals.",
        "limits": "Recognition quality and response time depend on the microphone, room, platform speech service, selected model, and requested action. Neural voice cold-start time depends on the host; the worker temporarily uses model memory while active. The published response times come from synthetic questions with silent playback; a person's own voice in a real room with the speakers on has not been measured. Physical capture and audible output must be tested on each device.",
        "status": "Implemented; hardware-dependent",
    },
    {
        "slug": "browser-app-control",
        "examples": [
            {
                "title": "Look something up",
                "ask": "Go to Wikipedia's artificial-intelligence page and summarize the introduction.",
                "card": [
                    "Go to en.wikipedia.org in the browser."
                ],
                "result": "Opening a page in Heliox's own browser is a system-level step, so it waits for approval. Reading the page after that changes nothing and does not ask."
            },
            {
                "title": "Click and type on a page",
                "ask": "Type \"hello there\" in the search box, then click Download.",
                "card": [
                    "Type 11 characters into #q.",
                    "Click \"Download\" on the page."
                ],
                "result": "Each click and each typed text is its own line on the card, and you can untick one. A form Heliox submits cannot be undone."
            },
            {
                "title": "Close an application",
                "ask": "Close Notepad.",
                "card": [
                    "Close Notepad (unsaved work would be lost)."
                ],
                "result": "Closing a window is marked destructive, so it always waits for you. Afterwards Heliox checks that the window is gone."
            }
        ],
        "details": [
            [
                "Two kinds of browsing",
                "\"Open this page\" can use your normal browser, as if you had clicked a link. To read, click or fill in a page, Heliox uses its own Chromium, an optional part you choose at setup."
            ],
            [
                "Finding the right app",
                "Heliox looks for an installed application by its display name. A missing or ambiguous name fails with a message. It does not open the closest guess."
            ],
            [
                "Addresses it will not follow",
                "A password or token inside a web address is taken out and the request stops. An address on your own network is reached only when you named it, and the card shows it."
            ]
        ],
        "related": "The <a href=\"/ai-agent-approval-and-undo.html\">approval and undo page</a> explains the card. For repeated pages, compare with <a href=\"/heliox-vs-traditional-automation.html\">scripts and RPA</a>. You can also <a href=\"/voice-control.html\">ask by voice</a>, or leave a longer task to a <a href=\"/autonomous-workflows.html\">background job</a>.",
        "eyebrow": "Browser and application control",
        "title": "Browser and application control by an AI agent",
        "lede": "Heliox can open websites and installed applications, inspect supported browser interfaces, choose a likely target, act, and report what actually happened instead of declaring success after dispatch alone.",
        "meta_title": "Browser and application control by an AI agent | Heliox OS",
        "meta_description": "Heliox opens websites and apps, inspects supported browser interfaces, acts on a likely target and reports what actually happened instead of assuming success.",
        "facts": ["Browser + desktop actions", "Target resolution", "Postcondition checks"],
        "does": [
            "Opens URLs, navigates pages, and performs supported element-level browser actions.",
            "Resolves installed applications using platform-aware discovery rather than assuming an executable name.",
            "Uses the active task and visible context to disambiguate commands such as ‘click Launch’.",
            "Returns an explicit failure when the target is missing or the observed result does not match the plan.",
        ],
        "flow": ["Describe the outcome, not an implementation detail.", "Heliox selects a registered browser or application action.", "Risky or consequential actions pause for approval.", "A verifier or executor result determines the final status."],
        "safety": "Sending messages, making purchases, changing accounts, and other external effects can be irreversible. Heliox keeps these actions inside permission and approval gates. Its own browser goes through the same address check as its HTTP requests: a local network address is reached only when you asked for it, and the approval card names it.",
        "limits": "Heliox does not understand every third-party interface. Dynamic pages, anti-bot controls, inaccessible elements, missing credentials, and unsupported applications can block execution.",
        "status": "Implemented with platform limits",
    },
    {
        "slug": "accessibility-hands-free",
        "approval": {
            "title": "How do I approve a risky step without hands?",
            "intro": f"You cannot do it by voice. In v{VERSION} a card can be answered in these ways:",
            "rows": [
                [
                    "Way",
                    "Approve",
                    "Deny",
                    "Conditions"
                ],
                [
                    "Voice",
                    "No. A spoken \"yes\" approves nothing; Heliox points you to the card.",
                    "Yes. Say \"no\" or \"deny\".",
                    "Works for any pending card."
                ],
                [
                    "Pointer",
                    "Yes",
                    "Yes",
                    "Click Approve or Deny in the window."
                ],
                [
                    "Keyboard",
                    "Yes",
                    "Yes",
                    "Move to the button with Tab and press Enter or Space. Escape denies."
                ],
                [
                    "Camera gesture",
                    "Yes: thumbs-up, or an open palm pushed toward the camera",
                    "Yes: thumbs-down, or a palm pulled back",
                    "Gestures must be turned on. To approve, the card must have been on screen in the Command tab for at least one second, and your hand must leave the camera's view and come back after the card appears. Only the ticked steps are approved."
                ]
            ],
            "after": "A gesture answers a card raised by a spoken request in the same way as any other card. It needs a working camera and a hand you can raise and shape. Its accuracy has not been established across people, cameras and lighting. If you cannot use a pointer, a keyboard or those hand shapes, Heliox OS cannot be your whole solution: tasks with a risky step will stop at the card. Some requests are refused by voice outright: administrator steps, system schedules, writes the system would run by itself, and local network addresses."
        },
        "examples": [
            {
                "title": "All by voice",
                "ask": "What did I download today?",
                "card": [],
                "result": "Heliox lists the files out loud. Nothing changes on the computer, so there is no card."
            },
            {
                "title": "Stops at a card",
                "ask": "Delete the drafts folder in launch.",
                "card": [
                    "Delete the folder drafts in launch (14 files, 2.3 GB)."
                ],
                "result": "Heliox reads the step aloud and ends with \"Press Approve on the screen to go ahead.\" Saying \"no\" denies it. Saying \"yes\" does nothing."
            }
        ],
        "related": "Next: <a href=\"/voice-control.html\">what you can say to Heliox</a>, <a href=\"/gesture-gaze-control.html\">how gestures and gaze work</a>, <a href=\"/ai-agent-approval-and-undo.html\">what the approval card shows</a> and <a href=\"/whitepaper.html\">what is refused</a>. The <a href=\"/proof.html#coadaptation\">selection study</a> has results from simulated people only.",
        "meta_title": "Hands-Free Computer Control with Voice | Heliox OS",
        "meta_description": "What you can do with Heliox OS by voice, gesture and gaze, which steps still need a click, key or thumbs-up, and why it is not certified assistive technology.",
        "eyebrow": "Accessibility and hands-free operation",
        "title": "Hands-free computer control, and where it still needs hands",
        "lede": "You can ask Heliox OS for things by voice and move around with gestures. Risky steps then stop at a card that your voice cannot approve. Read this page before you rely on it.",
        "facts": ["Voice can ask and deny, never approve", "Camera gestures are opt-in", "Not certified assistive technology"],
        "does": [
            "Takes a spoken request for anything you could type, and answers out loud.",
            "Runs steps that need no approval straight away, such as reading files, checking the system, reminders, timers and quick answers.",
            "Lets you deny a card, stop a task or correct it by voice.",
            "Lets you say which file you mean when a request fits several. That answer never approves a step.",
            "Moves the pointer with your index finger and clicks with a pinch, if you turn on gesture cursor control. An open palm leaves that mode.",
            "Reads a coarse gaze region as a hint. Gaze cannot approve or start anything by itself.",
            "Keeps the keyboard, the pointer and the Stop button working whichever input you use."
        ],
        "flow": ["Turn on only the inputs that help you.", "Try a request that changes nothing first.", "Practise answering a card with the way you will really use.", "Keep a second way to stop: the keyboard, the pointer or another person."],
        "safety": "Camera and microphone features are off until you turn them on. Voice, gesture and gaze never raise what Heliox is allowed to do. An open palm or the word \"stop\" stops a task.",
        "limits": "Heliox OS is not certified assistive technology and has not been tested with people who depend on it. Do not make it your only way to use a computer, and do not use it where a mistake could hurt someone. Speech recognition depends on the microphone, the room and the speaker. If it stops twice within a day it stays off until you press \"Try again\", so keep a second way to ask.",
        "status": "Works with limits; not certified",
    },
    {
        "slug": "gesture-gaze-control",
        "examples": [
            {
                "title": "Approve a card by gesture",
                "ask": "Delete the drafts folder in launch.",
                "card": [
                    "Delete the folder drafts in launch (14 files, 2.3 GB)."
                ],
                "result": "Lower your hand out of view, then raise a thumbs-up, and the ticked step runs. If your hand was already up when the card appeared, Heliox says \"Lower your hand out of view, then raise it to approve by gesture.\""
            },
            {
                "title": "A gesture that is refused",
                "ask": "A thumbs-up while another tab is open.",
                "card": [
                    "Open the Command tab to approve. Gestures can approve only a dialog you have had time to see."
                ],
                "result": "Nothing is approved. The card must be on screen for at least one second first."
            }
        ],
        "details": [
            [
                "Built-in meanings",
                "Open palm stops the current task. Thumbs-up and a palm pushed forward approve. Thumbs-down and a palm pulled back deny. Every other gesture does nothing until you bind it in Settings."
            ],
            [
                "Moving the pointer",
                "Gesture cursor control is a separate switch, off by default. Your index finger moves the pointer, a pinch clicks and an open palm leaves the mode. Other gestures wait while it is on."
            ],
            [
                "How false triggers are reduced",
                "A gesture must hold for five frames in a row, with a wait of 1.2 seconds between triggers. A check that a real hand is present can only reject a gesture, never create one."
            ]
        ],
        "related": "Read <a href=\"/accessibility-hands-free.html\">hands-free computer control</a> for which steps still need another way to approve. <a href=\"/voice-control.html\">Voice control</a> covers speaking, <a href=\"/ai-agent-approval-and-undo.html\">approval and undo</a> covers the card, and the <a href=\"/proof.html\">evidence page</a> states what has not been measured.",
        "eyebrow": "Gesture and gaze control",
        "title": "Gesture and gaze control for your computer",
        "lede": "The camera pipeline derives hand gestures and a coarse gaze region on the user's device. It combines temporal and spatial checks to reduce face-driven and single-frame false positives.",
        "meta_title": "On-device gesture and gaze computer control | Heliox OS",
        "meta_description": "Heliox reads hand gestures and a coarse gaze region on your device, with temporal and spatial checks that reduce face-driven and single-frame false positives.",
        "facts": ["On-device inference", "Temporal confirmation", "Coarse gaze regions"],
        "does": [
            "Tracks hand landmarks and uses depth-aware geometry for supported gesture labels.",
            "Requires stable evidence across frames before emitting consequential gesture events.",
            "Rejects candidates without a valid hand and applies face-exclusion checks.",
            "Publishes only a coarse gaze label and confidence; camera frames are not sent to Heliox's daemon.",
        ],
        "flow": ["Start the camera and confirm the preview.", "Allow the model to acquire a hand or face.", "Hold a supported gesture long enough for temporal confirmation.", "Use a non-camera control to stop or approve when required."],
        "safety": "A gesture can approve only the ticked steps of a card you have had on screen for at least a second. Gaze cannot approve or start anything by itself. Camera frames are processed on your computer and are not sent to Heliox's daemon.",
        "limits": "Lighting, camera placement, occlusion, skin visibility, motion blur, and model availability affect accuracy. Software tests do not prove performance on a user's physical camera.",
        "status": "Implemented; calibration required",
    },
    {
        "slug": "autonomous-workflows",
        "examples": [
            {
                "title": "Tell me when a file changes",
                "ask": "Watch report.docx and tell me when it changes.",
                "card": [],
                "result": "Telling you something needs no approval, so there is no card. Heliox says it once each time the file changes."
            },
            {
                "title": "Run a build when a file changes",
                "ask": "When report.docx changes, run npm run build.",
                "card": [
                    "Watch report.docx and run the command \"npm run build\" when it changes, without asking you each time."
                ],
                "result": "The card adds: \"A step of this trigger is one Heliox always asks about; approving the trigger approves it for every fire.\" Read that line twice before you approve."
            },
            {
                "title": "A daily command",
                "ask": "Every day at 9, run backup.cmd --full.",
                "card": [
                    "Every day at 9:00, run backup.cmd --full, without asking you each time."
                ],
                "result": "A system schedule always asks, and the card warns: \"The system will run this command by itself on its schedule, in this computer's local time, outside Heliox, until the task is removed.\" A spoken request cannot create one."
            }
        ],
        "details": [
            [
                "What a job may do alone",
                "A background job may do only what whoever started it could do directly. By itself it may not run shell commands or scripts, write into start-up places, or read the screen, the clipboard or environment variables."
            ],
            [
                "System schedules",
                "A schedule means the same on Windows, macOS and Linux: once, every so many minutes or hours, every day, chosen weekdays or one day of the month. One the system cannot run exactly is refused with what it can do. The command is one program with its arguments; pipes, redirects and several commands go in a script file."
            ],
            [
                "When a job is unsure or reaches a cost limit",
                "Nobody is there to ask, so a job whose request fits several files stops before its first change and tells you why. A job that reaches the cost limit you set stops and says so."
            ],
            [
                "Jobs and restarts",
                "A job can be paused, resumed and cancelled. After a restart, an interrupted job does not carry on by itself; you decide."
            ],
            [
                "Watching without acting",
                "\"Tell me when Chrome closes\" starts a watcher. It only looks, tells you once and gives up after a day."
            ]
        ],
        "related": "Compare this with <a href=\"/heliox-vs-traditional-automation.html\">scripts, macros and RPA</a> for work that never varies. See <a href=\"/ai-agent-approval-and-undo.html\">approval and undo</a> for the card, <a href=\"/whitepaper.html\">what is refused</a> for the limits, and <a href=\"/browser-app-control.html\">browser and app control</a> for the steps a job can take.",
        "eyebrow": "Autonomous workflows",
        "title": "Background jobs and desktop workflows with approvals",
        "lede": "Heliox can plan multi-step work, run independent actions, recover durable tasks, and offer a next step. High-risk or irreversible steps stay behind your approval.",
        "meta_title": "Autonomous desktop workflows with approval gates | Heliox OS",
        "meta_description": "Heliox plans multi-step work, runs independent actions, recovers durable tasks and offers a next step, keeping high-risk or irreversible effects supervised.",
        "facts": ["Durable jobs", "Bounded parallelism", "Interruptible execution"],
        "does": [
            "Breaks a goal into registered actions and routes them to specialist agents.",
            "Runs independent work concurrently within configured resource and agent limits.",
            "Stores durable job state so supported tasks can recover after interruption.",
            "Limits a background job to what whoever started it could do directly. A trigger's stored steps obey whoever made the trigger, when it is made and at every fire.",
            "Uses narration, proactive suggestions, and learned risk as advisory companion signals.",
        ],
        "flow": ["State an outcome and relevant constraints.", "Inspect the plan when supervision is required.", "Approve only the steps on the card; an approval does not cover later ones.", "Review verified outputs and optional next-step suggestions."],
        "safety": "Autonomy is bounded by source policy, credentials, permission tiers, approvals, timeouts, and stop controls. Background jobs may not run shell commands or write into places the system runs by itself, such as start-up folders and shell profiles. Learned models may increase caution but cannot grant permission.",
        "limits": "Not every task can recover cleanly, and not every external effect is reversible. Model quality, provider latency, application support, and missing context can still cause a plan to fail.",
        "status": "Implemented with bounded autonomy",
    },
    {
        "slug": "plugin-marketplace",
        "examples": [
            {
                "title": "Weather",
                "ask": "What's the weather in Lisbon?",
                "card": [
                    "Run the plugin tool get_weather. I can't tell in advance what it changes."
                ],
                "result": "The weather plugin declares two tools, one network domain and no credentials. Heliox cannot know what a plugin's code does, so the card says so."
            },
            {
                "title": "Turn off a light",
                "ask": "Turn off the kitchen light.",
                "card": [
                    "Run the plugin tool ha_set_light. I can't tell in advance what it changes."
                ],
                "result": "The Home Assistant plugin declares your server's address and token as credentials, and marks itself as able to change things. It therefore cannot run straight from the marketplace page; it goes through a plan and a card."
            }
        ],
        "details": [
            [
                "What the card warns about",
                "A plugin runs \"in a process of its own with your own access: the limits its plugin declares are checked inside that process and do not stop every file, network or program it could reach.\" Install plugins you would trust as programs."
            ],
            [
                "What happens at install",
                "Heliox shows the declared capabilities, downloads only the files in the reviewed catalog, checks each one's SHA-256 and signs the installed copy so a later change is noticed."
            ],
            [
                "Publish your own",
                "Send a pull request with the plugin folder and its catalog entry. A maintainer reviews it, and merging publishes it without a new app release. A plugin only for yourself can be created in the app."
            ]
        ],
        "related": "To connect tools from other MCP servers instead, see the <a href=\"/developers\">developer page</a>. The <a href=\"/whitepaper.html\">security page</a> covers what always asks, <a href=\"/ai-agent-approval-and-undo.html\">approval and undo</a> covers the card, and <a href=\"/voice-control.html\">voice control</a> covers asking for a plugin out loud.",
        "eyebrow": "Plugin marketplace",
        "title": "Plugins for Heliox OS, and what to check first",
        "lede": "Plugins add actions and integrations through declared manifests. The public marketplace is repository-governed so a submission can be reviewed, tested, and distributed without rebuilding the desktop application for every listing change.",
        "meta_title": "Moderated plugin marketplace for agent actions | Heliox OS",
        "meta_description": "Heliox plugins add actions and integrations through declared manifests, listed in a repository-moderated marketplace with hash verification and review.",
        "facts": ["Manifest-declared capabilities", "Hash verification", "Repository moderation"],
        "does": [
            "Lists approved marketplace packages from a versioned public catalog.",
            "Verifies package files against approved SHA-256 metadata during installation.",
            "Shows requested capabilities before the plugin becomes active.",
            "Allows contributors to propose marketplace entries through a reviewed pull request.",
        ],
        "flow": ["Author a plugin and its manifest.", "Submit the package metadata through the marketplace contribution path.", "Pass automated validation and maintainer review.", "Users install the approved, integrity-checked package from the app."],
        "safety": "Marketplace approval does not make arbitrary plugin code harmless. Plugins remain constrained by declared capabilities and Heliox's runtime policy, and sensitive integrations still require user credentials.",
        "limits": "Platform dependencies, external API changes, revoked credentials, and plugin-specific bugs can prevent a listed integration from working. Availability is not a guarantee of every third-party service.",
        "status": "Implemented with moderated catalog",
    },
    {
        "slug": "neural-research",
        "related": "For inputs you can use today, see <a href=\"/voice-control.html\">voice control</a>, <a href=\"/gesture-gaze-control.html\">gestures and gaze</a> and <a href=\"/accessibility-hands-free.html\">hands-free control</a>. The <a href=\"/proof.html\">evidence page</a> lists what is and is not proven.",
        "eyebrow": "Heliox OS neural intent research",
        "title": "Synthetic and recorded EEG research, not validated live brain control.",
        "lede": "Heliox OS includes a bounded neural-intent research path for BrainFlow synthetic signals, recorded EEG playback, and the public PhysioNet EEGBCI motor-imagery dataset.",
        "meta_title": "Neural intent research on EEG, not live control | Heliox OS",
        "meta_description": "Heliox OS neural intent research uses BrainFlow synthetic signals, recorded EEG playback and the PhysioNet EEGBCI dataset, with no live brain-control claim.",
        "facts": ["Synthetic signals", "Recorded EEG", "Non-neural arming required"],
        "does": [
            "Streams BrainFlow synthetic-board data through the neural ingestion contract.",
            "Replays recorded EEG so the classifier and action proposal pipeline can be tested deterministically.",
            "Benchmarks motor-imagery decoding with public EEGBCI data and an MNE CSP/LDA workflow.",
            "Shows a Brain interface section in Settings (since v0.17.0) that says what works in software today and what waits for a headset. The section records, uploads and signs up for nothing.",
            "Maps a recognized neural intent only to a bounded proposal that still needs independent arming and confirmation.",
        ],
        "flow": ["Select synthetic or recorded input.", "Run preprocessing and a reproducible classifier benchmark.", "Map the result to a bounded Heliox intent proposal.", "Use a separate non-neural control to arm or confirm any action."],
        "safety": "A neural signal cannot self-arm, widen permissions, or directly control a dangerous physical action. The research path is not a medical device and has no clinical claim.",
        "limits": "Synthetic and recorded-data results are not evidence of live EEG accuracy, individual calibration, brain control, medical utility, or clinical validation. Nothing has been tested with a live headset on a person, and physical control is turned off in code. Physical hardware work remains unverified until tested with participants and an actual device.",
        "status": "Software-verified; no live EEG claim",
        "faq": [
            {
                "question": "Can Heliox OS be controlled by the brain today?",
                "answer": "Not as a validated live product. Heliox OS currently provides software-verified BrainFlow synthetic-board and recorded PhysioNet EEGBCI paths. A real headset, participant calibration, and human validation are still required before any live brain-control claim.",
            },
            {
                "question": "What neural or EEG evidence exists for Heliox OS?",
                "answer": "The public implementation covers synthetic signal ingestion, recorded EEG replay, and a reproducible motor-imagery CSP/LDA benchmark. These tests validate the software pipeline, not live EEG accuracy or medical utility.",
            },
            {
                "question": "Can a neural signal approve a dangerous Heliox action?",
                "answer": "No. Neural input can only propose a bounded intent. Independent non-neural arming, Heliox policy checks, and any required user approval remain mandatory.",
            },
        ],
    },
    {
        "slug": "subscription-models",
        "related": "Compare the choices on the <a href=\"/cost.html\">cost page</a>, or <a href=\"/local-ai-assistant.html\">run a local model</a> instead. If you came from Anthropic's app, see <a href=\"/claude-cowork-alternative.html\">the Claude Cowork comparison</a>. <a href=\"/download.html\">Download Heliox OS</a> to set it up.",
        "eyebrow": "Codex and Claude subscription model access",
        "title": "Use your existing AI subscription without handing Heliox your login.",
        "lede": "Heliox can ask an officially authenticated Codex or Claude Code CLI to produce a text-only plan while keeping credentials, tools, approvals, execution, and verification inside their proper trust boundaries.",
        "meta_description": "Heliox can ask an officially signed-in Codex or Claude Code CLI for a text-only plan without taking your login. Approvals and execution stay in Heliox.",
        "facts": ["Official provider CLI", "Selectable provider model", "Bounded usage evidence"],
        "does": [
            "Checks provider CLI availability and login status without reading or copying OAuth files.",
            "Lets the user choose a provider-owned model or keep the official CLI default.",
            "Runs the CLI as a text-only model helper in a sterile temporary directory with provider tools disabled or rejected.",
            "Shows Heliox prompt estimates and provider-reported input, cached input, uncached input, and output separately from metered API spend.",
        ],
        "flow": [
            "Install the official Codex or Claude Code CLI and sign in with the provider.",
            "Choose Existing AI subscription in Heliox Settings or first-run setup.",
            "Select an available model or leave the provider default.",
            "Submit a task; Heliox validates the returned plan and retains every policy, approval, execution, and verification gate.",
        ],
        "safety": "A subscription is model access, not action authority. Heliox does not import provider credentials, rejects provider tool activity, and never lets a model approve or execute its own proposal.",
        "limits": "Availability, eligible plans, models, latency, and quotas are provider-owned. The published benchmark covers one Codex CLI account and three fixed planning-only prompts; it does not establish Claude behavior, action execution, or unlimited use.",
        "status": f"Available in v{VERSION}; provider-dependent",
    },
]


def render_markdown(page: dict[str, object]) -> str:
    bullets = lambda values: "\n".join(f"- {value}" for value in values)
    steps = "\n".join(f"{index}. {value}" for index, value in enumerate(page["flow"], 1))
    faq = ""
    if page.get("faq"):
        faq_items = "\n\n".join(
            f"### {item['question']}\n\n{item['answer']}" for item in page["faq"]
        )
        faq = f"\n\n## Neural intent FAQ\n\n{faq_items}"
    extra = ""
    if page.get("speed"):
        extra += f"\n\n## How fast it answers\n\n{SPEED_CONDITIONS}\n\n{answers.block_markdown(answers.table(SPEED_ROWS))}\n\n{answers.inline_markdown(answers.SPEED_NOTE)}"
    if page.get("approval"):
        item = page["approval"]
        extra += f"\n\n## {item['title']}\n\n{item['intro']}\n\n{answers.block_markdown(answers.table(item['rows']))}\n\n{item['after']}"
    if page.get("examples"):
        extra += f"\n\n## Worked examples\n\nThe sentences on the card are the ones v{VERSION} builds for these steps." + "".join(
            f"\n\n### {item['title']}\n\nYou ask: \"{item['ask']}\"\n\n"
            + ("Heliox shows:\n\n" + "\n".join(f"- {line}" for line in item["card"]) + "\n\n" if item["card"] else "")
            + item["result"]
            for item in page["examples"]
        )
    if page.get("details"):
        extra += "".join(f"\n\n## {title}\n\n{text}" for title, text in page["details"])
    related = re.sub(r'<a href="([^"]+)">(.*?)</a>', lambda m: f"[{m.group(2)}]({answers.twin(m.group(1))})", str(page["related"]))
    commands = ""
    if page.get("commands"):
        command_items = "\n".join(
            f"- {group}: " + ", ".join(f'"{example}"' for example in examples) + f". {note}"
            for group, examples, note in page["commands"]
        )
        commands = f"\n\n## Built-in voice commands\n\n{page['commands_intro']}\n\n{command_items}"
    return f"""# {page['title']}

> {page['lede']}

Status: **{page['status']}**

## What Heliox does

{bullets(page['does'])}{extra}{commands}

## Typical flow

{steps}

## Safety boundary

{page['safety']}

## Known limitations

{page['limits']}{faq}

## Related pages

{related}

## Verify the implementation

- [Machine-readable capability catalog]({SITE}/capabilities.json)
- [Evidence and limitations]({SITE}/proof.md)
- [Source repository](https://github.com/VyomKulshrestha/Heliox-OS)

Heliox OS is MIT-licensed. [Download the current release](https://github.com/VyomKulshrestha/Heliox-OS/releases).
"""


def render_html(page: dict[str, object]) -> str:
    esc = lambda value: html.escape(str(value), quote=True)
    slug = esc(page["slug"])
    facts = "".join(f"<span>{esc(value)}</span>" for value in page["facts"])
    does = "".join(f"<li>{esc(value)}</li>" for value in page["does"])
    flow = "".join(f"<li>{esc(value)}</li>" for value in page["flow"])
    extra_cards = ""
    if page.get("speed"):
        extra_cards += (
            f'\n      <article class="card wide" id="response-time"><h2>How fast it answers</h2><p>{esc(SPEED_CONDITIONS)}</p>'
            f'{answers.block_html(answers.table(SPEED_ROWS))}<p>{answers.inline_html(answers.SPEED_NOTE)}</p></article>'
        )
    if page.get("approval"):
        item = page["approval"]
        extra_cards += (
            f'\n      <article class="card wide limit" id="approval"><div class="status">Read this first</div><h2>{esc(item["title"])}</h2>'
            f'<p>{esc(item["intro"])}</p>{answers.block_html(answers.table(item["rows"]))}<p>{esc(item["after"])}</p></article>'
        )
    if page.get("examples"):
        examples = "".join(
            f'<h3>{esc(item["title"])}</h3><p>You ask: &ldquo;{esc(item["ask"])}&rdquo;</p>'
            + ("<p>Heliox shows:</p><ul>" + "".join(f"<li><strong>{esc(line)}</strong></li>" for line in item["card"]) + "</ul>" if item["card"] else "")
            + f'<p>{esc(item["result"])}</p>'
            for item in page["examples"]
        )
        extra_cards += (
            '\n      <article class="card wide" id="examples"><h2>Worked examples</h2>'
            f"<p>The sentences on the card are the ones v{VERSION} builds for these steps.</p>{examples}</article>"
        )
    if page.get("details"):
        extra_cards += "".join(
            f'\n      <article class="card"><h2>{esc(title)}</h2><p>{esc(text)}</p></article>' for title, text in page["details"]
        )
    commands_card = ""
    if page.get("commands"):
        command_items = "".join(
            f"<li><strong>{esc(group)}:</strong> "
            + ", ".join(f"&ldquo;{esc(example)}&rdquo;" for example in examples)
            + f". {esc(note)}</li>"
            for group, examples, note in page["commands"]
        )
        commands_card = (
            '\n      <article class="card wide" id="built-in-commands"><div class="status">Built in since v0.15.0; expanded in v0.16.0</div>'
            f'<h2>Built-in voice commands</h2><p>{esc(page["commands_intro"])}</p><ul>{command_items}</ul></article>'
        )
    webpage = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page["title"],
            "description": page["lede"],
            "url": f"{SITE}/{slug}.html",
            "isPartOf": {"@type": "WebSite", "name": "Heliox OS", "url": f"{SITE}/"},
            "about": {"@type": "SoftwareApplication", "@id": f"{SITE}/#software", "name": "Heliox OS", "operatingSystem": "Windows, macOS, Linux"},
            "breadcrumb": {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Heliox OS", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": page["eyebrow"], "item": f"{SITE}/{slug}.html"},
                ],
            },
        }
    structured_data: dict[str, object] = webpage
    faq_section = ""
    if page.get("faq"):
        webpage["about"] = {
            "@type": "SoftwareApplication",
            "@id": f"{SITE}/#software",
            "name": "Heliox OS",
            "alternateName": "Heliox",
            "operatingSystem": "Windows, macOS, Linux",
        }
        questions = [
            {
                "@type": "Question",
                "name": item["question"],
                "acceptedAnswer": {"@type": "Answer", "text": item["answer"]},
            }
            for item in page["faq"]
        ]
        webpage.pop("@context")
        structured_data = {
            "@context": "https://schema.org",
            "@graph": [
                webpage,
                {
                    "@type": "FAQPage",
                    "@id": f"{SITE}/{slug}.html#faq",
                    "mainEntity": questions,
                },
            ],
        }
        faq_html = (
            '<section class="grid" id="faq" aria-label="Neural intent questions">'
            + "".join(
                f'<article class="card wide"><h2>{esc(item["question"])}</h2>'
                f'<p>{esc(item["answer"])}</p></article>'
                for item in page["faq"]
            )
            + "</section>"
        )
        faq_section = f"    {faq_html}\n"
    structured = json.dumps(structured_data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page.get('meta_title') or str(page['eyebrow']) + ' | Heliox OS')}</title>
  <meta name="description" content="{esc(page.get('meta_description') or page['lede'])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{SITE}/{slug}.html">
  <link rel="alternate" type="text/markdown" href="{SITE}/{slug}.md">
  {site_links.social_tags(str(page.get('meta_title') or str(page['eyebrow']) + ' | Heliox OS'), str(page.get('meta_description') or page['lede']), f"{SITE}/{slug}.html")}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap">
  <link rel="stylesheet" href="content-page.css">
  <script type="application/ld+json">{structured}</script>
</head>
<body>
  <nav class="site-nav"><div class="shell nav-inner">
    <a class="brand" href="/"><span>HELIOX</span> OS</a>
    <div class="nav-links"><a href="/download.html">Download</a><a href="/faq.html">FAQ</a><a href="/proof.html">Evidence</a><a href="https://github.com/VyomKulshrestha/Heliox-OS">GitHub</a><a class="sponsor" href="https://github.com/sponsors/VyomKulshrestha">Sponsor</a></div>
  </div></nav>
  <main class="shell">
    <div class="breadcrumb"><a href="/">Heliox OS</a> / Use cases / {esc(page['eyebrow'])}</div>
    <header class="hero">
      <div class="eyebrow">{esc(page['eyebrow'])}</div>
      <h1>{esc(page['title'])}</h1>
      <p class="lede">{esc(page['lede'])}</p>
      <div class="truth-strip">{facts}</div>
    </header>
    <section class="grid" aria-label="Capability details">
      <article class="card wide"><div class="status">{esc(page['status'])}</div><h2>What Heliox does</h2><ul>{does}</ul></article>{extra_cards}{commands_card}
      <article class="card"><h2>Typical flow</h2><ol class="steps">{flow}</ol></article>
      <article class="card"><h2>Safety boundary</h2><p>{esc(page['safety'])}</p></article>
      <article class="card wide limit"><div class="status">Known limits</div><h2>Where this can fail</h2><p>{esc(page['limits'])}</p></article>
      <article class="card wide" id="related"><h2>Related pages</h2><p>{page['related']}</p></article>
    </section>
{faq_section}    <section class="cta"><div><h2>Inspect the evidence</h2><p>Read generated coverage, measured latency, hardware boundaries, and known limitations.</p></div><a href="/proof.md">Open proof center</a></section>
  </main>
  <footer>{site_links.render()}<div class="shell footer-inner"><span>Heliox OS · MIT licensed</span><span><a href="/{slug}.md">Markdown version</a> · <a href="/llms.txt">Agent index</a></span></div></footer>
</body>
</html>
"""


def main() -> None:
    for page in PAGES:
        slug = str(page["slug"])
        (ROOT / f"{slug}.md").write_text(render_markdown(page), encoding="utf-8", newline="\n")
        (ROOT / f"{slug}.html").write_text(render_html(page), encoding="utf-8", newline="\n")
    print(f"Generated {len(PAGES)} paired use-case pages.")


if __name__ == "__main__":
    main()
