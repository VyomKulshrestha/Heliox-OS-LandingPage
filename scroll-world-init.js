(() => {
    const world = document.getElementById('scroll-world');

    const mount = () => window.mountScrollWorld(world, {
        mediaVersion: '17',
        sceneScroll: 1.58,
        crossfade: 0.08,
        sections: [
            {
                id: 'awakening',
                label: 'Awakening',
                anchors: ['#top'],
                eyebrow: 'v0.18.0 / OPEN-SOURCE DESKTOP AGENT',
                title: 'Tell Heliox what you want done on your computer.',
                body: 'It shows the plan, has it checked before it acts, and can put things back afterwards. You can type to it or talk to it, and it answers out loud. With the live companion on, it speaks up the second before you send a mistake.',
                accent: '#6deeff',
                align: 'left',
                still: 'assets/scroll-world/posters/clip-01-start.webp',
                clip: 'assets/scroll-world/enhanced/clip-01-ai-1440p.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-01.mp4',
                hold: {
                    still: 'assets/scroll-world/enhanced/clip-01-hold-4k.webp',
                    time: 0.504,
                    scrollStart: 0.34,
                    scrollEnd: 0.58
                },
                scroll: 1.9,
                metrics: [
                    { target: 162, label: 'kinds of action' },
                    { target: 30, suffix: '+', label: 'opt-in gestures' },
                    { target: 21, label: 'specialist agents' },
                    { value: '5', label: 'permission tiers' }
                ],
                cta: {
                    primary: { label: 'Download v0.18.0', href: 'https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.18.0' },
                    secondary: { label: 'Explore source', href: 'https://github.com/VyomKulshrestha/Heliox-OS' }
                }
            },
            {
                id: 'features',
                label: 'Perception',
                anchors: ['#features'],
                eyebrow: 'WAYS TO ASK',
                title: 'Type, talk or point.',
                body: 'Every way of asking goes through the same plan, checks and approvals. Microphone and camera features stay off until you turn them on.',
                accent: '#77efff',
                align: 'right',
                still: 'assets/scroll-world/posters/clip-02-start.webp',
                clip: 'assets/scroll-world/clip-02.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-02.mp4',
                signals: [
                    { title: 'Voice', body: 'Say "Hey Heliox" and ask. It answers out loud and stops talking when you start.' },
                    { title: '30+ hand gestures', body: 'Poses, motion gestures and cursor control through your camera, processed on your computer.' },
                    { title: 'Screen context', body: '"Read my screen" runs text recognition when you ask. What is on screen never approves an action.' },
                    { title: 'Text only', body: 'Turn off "Speak aloud" and everything stays on screen as text.' }
                ]
            },
            {
                id: 'jarvis',
                label: 'Cognition',
                anchors: ['#jarvis', '#cognitive'],
                eyebrow: 'WHILE YOU WORK',
                title: 'It speaks up before you send a mistake.',
                body: 'Turn on the live companion and it notices a wrong weekday, a wrong sum, a pasted key or a risky command, and says so at your next pause.',
                accent: '#b998ff',
                align: 'left',
                still: 'assets/scroll-world/posters/clip-03-start.webp',
                clip: 'assets/scroll-world/clip-03.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-03.mp4',
                signals: [
                    { title: 'What it never reads', body: 'Password fields, password managers, its own window, and any app outside the choice you made.' },
                    { title: 'What it keeps', body: 'What the companion reads is not logged, stored or sent.' },
                    { title: 'Correct a running task', body: 'Ask a question, change the task or stop it while it is still running.' },
                    { title: 'Next steps', body: 'It can offer a next step after a checked result. You decide whether it runs.' }
                ]
            },
            {
                id: 'release',
                label: 'v0.18 Release',
                anchors: ['#release', '#architecture'],
                eyebrow: 'HELIOX OS v0.18.0 / 25 DECEMBER 2026',
                title: 'You choose which apps it may read.',
                body: 'A new install reads no app by itself before you answer. After that, the name and title of the window in front go with your request to the model you chose, a cloud model included. From your last word to the first sound of the answer took 1.48 to 2.10 s (median by voice) and up to 4.33 s, on one laptop with synthetic questions, 24 November 2026.',
                accent: '#c4a4ff',
                align: 'right',
                still: 'assets/scroll-world/posters/clip-04-start.webp',
                clip: 'assets/scroll-world/clip-04.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-04-stream.mp4',
                metrics: [
                    { value: '85 / 106', label: 'changing actions checked afterwards' },
                    { value: '3', label: 'reviewers on the approval card' },
                    { target: 162, label: 'kinds of action' }
                ],
                signals: [
                    { title: 'One question', body: 'When a request fits several files, Heliox asks which one you mean and waits.' },
                    { title: 'What a task has cost', body: 'The approval card shows what the request has spent on model calls.' },
                    { title: 'Steps left out are named', body: 'The card says which step cannot be done, and why.' },
                    { title: 'Known limits', body: 'Installers are not code-signed yet. No live headset test of the Brain interface.' }
                ],
                cta: {
                    primary: { label: 'Get v0.18.0', href: 'https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.18.0' },
                    secondary: { label: 'What is new and known limits', href: 'release-0-18.html' }
                }
            },
            {
                id: 'about',
                label: 'About',
                anchors: ['#about'],
                eyebrow: 'THE HUMAN IN THE LOOP',
                title: 'Hi, I’m Vyom.',
                body: 'A pre-final year Computer Science student at VIT, building next-generation AI systems and intelligent developer experiences.',
                accent: '#71e9ff',
                align: 'left',
                still: 'assets/scroll-world/posters/clip-05-start.webp',
                clip: 'assets/scroll-world/clip-05.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-05.mp4',
                scroll: 2.15,
                copyStart: 0.62,
                copyFadeIn: 0.14,
                profile: {
                    portrait: 'image.png',
                    name: 'Vyom Kulshrestha',
                    role: 'Creator of Heliox OS'
                },
                signals: [
                    { title: 'Why Heliox exists', body: 'To unite autonomous agents, multimodal intelligence, and system-level automation in one coherent experience.' },
                    { title: 'Open invitation', body: 'Developers, contributors, recruiters, and anyone building the future of human-computer interaction are welcome.' }
                ],
                cta: {
                    primary: { label: 'Connect on LinkedIn', href: 'https://www.linkedin.com/in/vyomkulshrestha' },
                    secondary: { label: 'Email Vyom', href: 'mailto:vyomkulshrestha2004@gmail.com' }
                }
            },
            {
                id: 'actions',
                label: 'Actions',
                anchors: ['#actions'],
                eyebrow: 'WHAT IT CAN DO',
                title: '162 kinds of action.',
                body: 'Files, applications, the browser, code, packages, windows, Git, devices, schedules and connected services. What is available depends on your system, permissions and accounts.',
                accent: '#67efff',
                align: 'right',
                still: 'assets/scroll-world/continuation/posters/clip-06-start.jpg',
                clip: 'assets/scroll-world/continuation/clip-06.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-06.mp4',
                metrics: [
                    { target: 162, label: 'declared actions' },
                    { target: 17, label: 'capability groups' },
                    { value: '162/162', label: 'actions with a provider' }
                ],
                signals: [
                    { title: 'Operate', body: 'Files, processes, shell, windows, packages, power, audio, display, network, and clipboard.' },
                    { title: 'Build', body: 'Code execution, Git workflows, environment variables, plugins, WASM, and reusable skills.' },
                    { title: 'Observe', body: 'Browser pages, screenshots, text on screen, system information, and scheduled tasks.' }
                ],
                cta: {
                    primary: { label: 'Explore all 162 actions', href: '#capability-explorer-dialog' },
                    secondary: { label: 'Inspect evidence', href: 'proof.html#capability-coverage' }
                }
            },
            {
                id: 'plugins',
                label: 'Ecosystem',
                anchors: ['#plugins'],
                eyebrow: 'EXTEND IT',
                title: 'Add plugins without giving up the checks.',
                body: 'Reviewed marketplace plugins and signed local ones add weather, music or smart-home actions. Plugin actions pass through the same permissions and approvals.',
                accent: '#c89cff',
                align: 'left',
                still: 'assets/scroll-world/continuation/posters/clip-07-start.jpg',
                clip: 'assets/scroll-world/continuation/clip-07.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-07.mp4',
                signals: [
                    { title: 'Weather', body: 'Ask for the weather in a place, by voice or text.' },
                    { title: 'Spotify control', body: 'Playback, search and playlists.' },
                    { title: 'Home Assistant', body: 'Connect smart-home devices.' },
                    { title: 'Signed plugins', body: 'Unsigned or changed local packages are rejected before their code is loaded.' }
                ]
            },
            {
                id: 'security',
                label: 'Security',
                anchors: ['#security'],
                eyebrow: 'IS IT SAFE?',
                title: 'The plan comes before anything runs.',
                body: 'Risky steps wait for you to press Approve. Reviewers can stop a plan or ask for your approval; none can remove an approval a step needs.',
                accent: '#8feee1',
                align: 'right',
                still: 'assets/scroll-world/continuation/posters/clip-08-start.jpg',
                clip: 'assets/scroll-world/continuation/clip-08.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-08.mp4',
                signals: [
                    { title: 'Five permission tiers', body: 'System changes and destructive steps wait for approval.' },
                    { title: 'Three reviewers', body: 'They answer in one strip on the card: Clear, Flagged, Stopped or Did not run.' },
                    { title: 'Undo and receipts', body: 'Undo puts back recorded file, clipboard and setting changes. Each task that ran actions leaves a signed receipt.' },
                    { title: 'Not everything can be undone', body: 'Messages, web forms, shell commands and package changes cannot. The card says so before you approve.' }
                ],
                cta: {
                    primary: { label: 'How plans are checked', href: 'whitepaper.html' },
                    secondary: { label: 'Privacy policy', href: 'privacy.html' }
                }
            },
            {
                id: 'install',
                label: 'Install',
                anchors: ['#install', '#try'],
                eyebrow: 'INSTALL',
                title: 'Windows, macOS and Linux.',
                body: 'Free and MIT-licensed. Nothing else is installed until you press "Set up Heliox", and each part shows its size first. The installers are not code-signed yet, so Windows and macOS warn before the first open.',
                accent: '#76ebff',
                align: 'left',
                still: 'assets/scroll-world/continuation/posters/clip-09-start.jpg',
                clip: 'assets/scroll-world/continuation/clip-09.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-09-stream.mp4',
                signals: [
                    { title: 'Windows 10 and 11', body: 'Run the setup .exe. In the SmartScreen window choose More info, then Run anyway. Smart App Control on Windows 11 blocks it.' },
                    { title: 'macOS 10.15 or later', body: 'Choose the .dmg for Apple Silicon or Intel. If macOS cannot verify the app, use Open Anyway in Privacy & Security.' },
                    { title: 'Linux (x86_64)', body: 'Install the .deb or .rpm, or run the AppImage.' },
                    { title: 'Your model', body: 'Add your own key, sign in with a Codex or Claude subscription, or use a local model.' }
                ],
                cta: {
                    primary: { label: 'Download v0.18.0', href: 'https://github.com/VyomKulshrestha/Heliox-OS/releases/tag/v0.18.0' },
                    secondary: { label: 'Files, warnings and checksums', href: 'download.html' }
                }
            },
            {
                id: 'contact',
                label: 'Horizon',
                anchors: ['#contact'],
                eyebrow: 'OPEN SOURCE',
                title: 'Read the code. Try it. Say what broke.',
                body: 'Heliox OS is free and open source. Download it, inspect it, and report what does not work.',
                accent: '#bda1ff',
                align: 'left',
                still: 'assets/scroll-world/continuation/posters/clip-10-start.jpg',
                clip: 'assets/scroll-world/continuation/clip-10.mp4',
                clipAv1: 'assets/scroll-world/optimized-av1/clip-10.mp4',
                scroll: 2.2,
                cta: {
                    primary: { label: 'Download Heliox', href: 'https://github.com/VyomKulshrestha/Heliox-OS/releases' },
                    secondary: { label: 'Contribute on GitHub', href: 'https://github.com/VyomKulshrestha/Heliox-OS' },
                    tertiary: { label: 'Join Discord', href: 'https://discord.gg/EcEtkBfXU' }
                },
                footer: {
                    links: [
                        { label: 'About Heliox OS', href: 'what-is-heliox-os.html' },
                        { label: 'Download', href: 'download.html' },
                        { label: 'FAQ', href: 'faq.html' },
                        { label: 'Compare', href: 'open-source-computer-use-agents.html' },
                        { label: 'Approval and undo', href: 'ai-agent-approval-and-undo.html' },
                        { label: 'Cost', href: 'cost.html' },
                        { label: 'Benchmarks', href: 'proof.html' },
                        { label: 'Documentation', href: 'https://github.com/VyomKulshrestha/Heliox-OS#readme' },
                        { label: 'Privacy', href: 'privacy.html' },
                        { label: 'Security', href: 'whitepaper.html' },
                        { label: 'YouTube', href: 'https://www.youtube.com/@HelioxOS' }
                    ],
                    meta: '© 2026 HELIOX OS / v0.18.0'
                }
            }
        ]
    });

    let mounted = false;
    const mountOnIntent = () => {
        if (mounted) return;
        mounted = true;
        mount();
    };

    // Keep the server-rendered, animated hero as the fast first paint. The
    // heavier video scrubber mounts only when a visitor indicates intent to
    // explore, so content and LCP never depend on JavaScript or video metadata.
    ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach((eventName) => {
        window.addEventListener(eventName, mountOnIntent, { once: true, passive: true });
    });
    window.addEventListener('scroll', mountOnIntent, { once: true, passive: true });
    if (window.__helioxExploreRequested) mountOnIntent();
})();
