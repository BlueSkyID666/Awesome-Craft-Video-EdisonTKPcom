#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-17"
ACTIVE_SINCE = "2026-10-18"

RELATED_ALL = [
    ("Awesome Craft", "Awesome-Craft", "A curated list of open-source, self-hostable alternatives to popular SaaS tools."),
    ("Awesome Craft 3DPrinting", "Awesome-Craft-3DPrinting", "A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection."),
    ("Awesome Craft Agents", "Awesome-Craft-Agents", "A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs."),
    ("Awesome Craft AI", "Awesome-Craft-AI", "A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure."),
    ("Awesome Craft BSC", "Awesome-Craft-BSC", "A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB."),
    ("Awesome Craft Copilot", "Awesome-Craft-Copilot", "A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries."),
    ("Awesome Craft Creative", "Awesome-Craft-Creative", "A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design."),
    ("Awesome Craft CUDA", "Awesome-Craft-CUDA", "A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects."),
    ("Awesome Craft Cybersecurity", "Awesome-Craft-Cybersecurity", "A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security."),
    ("Awesome Craft DeepSeek", "Awesome-Craft-DeepSeek", "A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models."),
    ("Awesome Craft DevOps", "Awesome-Craft-DevOps", "A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools."),
    ("Awesome Craft DNA", "Awesome-Craft-DNA", "A curated list of open-source tools for DNA, genomics and synthetic biology."),
    ("Awesome Craft Dynamics365", "Awesome-Craft-Dynamics365", "A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration."),
    ("Awesome Craft Ethereum", "Awesome-Craft-Ethereum", "A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools."),
    ("Awesome Craft EV", "Awesome-Craft-EV", "A curated list of open-source software and hardware for electric vehicles and charging."),
    ("Awesome Craft Gemini", "Awesome-Craft-Gemini", "A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling."),
    ("Awesome Craft GitHub", "Awesome-Craft-GitHub", "A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling."),
    ("Awesome Craft Hardware", "Awesome-Craft-Hardware", "A curated list of open-source tools for PCB, FPGA, ASIC and chip design."),
    ("Awesome Craft Hyperliquid", "Awesome-Craft-Hyperliquid", "A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem."),
    ("Awesome Craft ImageGen", "Awesome-Craft-ImageGen", "A curated list of open-source AI image generation models, UIs and pipelines."),
    ("Awesome Craft Jarvis", "Awesome-Craft-Jarvis", "A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory."),
    ("Awesome Craft Malaysia", "Awesome-Craft-Malaysia", "A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately."),
    ("Awesome Craft Mars", "Awesome-Craft-Mars", "A curated list of open-source tools and open data for Mars missions and settlement planning."),
    ("Awesome Craft Neuro", "Awesome-Craft-Neuro", "A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology."),
    ("Awesome Craft Robotics", "Awesome-Craft-Robotics", "A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware."),
    ("Awesome Craft Salesforce", "Awesome-Craft-Salesforce", "A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations."),
    ("Awesome Craft SAP", "Awesome-Craft-SAP", "A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples."),
    ("Awesome Craft SecondBrain", "Awesome-Craft-SecondBrain", "A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs."),
    ("Awesome Craft Solana", "Awesome-Craft-Solana", "A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries."),
    ("Awesome Craft Space", "Awesome-Craft-Space", "A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more."),
    ("Awesome Craft Starlink", "Awesome-Craft-Starlink", "A curated list of open-source tools for Starlink and other LEO satellite internet systems."),
    ("Awesome Craft Steam", "Awesome-Craft-Steam", "A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays."),
    ("Awesome Craft Video", "Awesome-Craft-Video", "A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes."),
    ("Awesome Craft VideoGen", "Awesome-Craft-VideoGen", "A curated list of open-source AI video generation models and pipelines, including HunyuanVideo, Wan, LTX-Video, Open-Sora, CogVideoX and similar projects."),
    ("Awesome Craft Web3", "Awesome-Craft-Web3", "A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure."),
]

TITLE = "Awesome Craft Video"
SLUG = "Awesome-Craft-Video"
TAGLINE = "A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes."
SVG = "craft-video.svg"
SVG_ALT = "Pixel-art workshop with a film-strip crate, a three-clip timeline and an encode meter board on a workbench, labelled CRAFT VIDEO"
LEAD = (
    "Open-source tools can now cover a large part of a video-making workflow: programmatic "
    "and code-based video, short-video automation pipelines, captions and subtitles, FFmpeg "
    "and transcoding, cutting and assembly, screen recording and live playout, and motion-graphics "
    "runtimes. Desktop non-linear editors such as Shotcut, Kdenlive, OpenShot, Olive and Flowblade, "
    "and motion or animation apps such as Natron, Friction, OpenToonz, Synfig Studio, Pencil2D, "
    "Tahoma2D and Blender, are listed in Awesome Craft Creative, not here. AI video generation "
    "models and pipelines such as HunyuanVideo, Wan, LTX-Video, Open-Sora and CogVideoX are listed "
    "in Awesome Craft VideoGen. Image generation models are listed in Awesome Craft ImageGen. "
    "This list does not include piracy tools or DRM-bypass downloaders. Every GitHub entry below "
    "was checked on 2026-11-17. Check each project's licence before you use it. Remotion is "
    "source-available under a custom licence rather than an OSI licence, and for-profit organisations "
    "above a size threshold need a paid company licence; that case, and other mixed, custom, "
    "archived or unlicensed projects, are flagged in the entry text."
)
LICENCE_NOTE = (
    "Read each project licence before you use it to make or publish video. Remotion uses a custom "
    "source-available licence rather than an OSI licence, and companies that are not eligible for "
    "the free licence need a paid company licence. Some trees, including FFmpeg, HandBrake and Cap, "
    "use a mix of licences. Where GitHub reported no standard SPDX licence but a licence file in the "
    "tree could be read, the entry text names it. Official Remotion templates in this snapshot have "
    "no licence file on GitHub."
)

C = [
    (
        "Programmatic and code-based video",
        None,
        [
            (
                "Editly",
                "mifi/editly",
                "Declarative command-line video editing tool and API. This snapshot last saw a push on 2025-02-20.",
            ),
            (
                "Manim",
                "3b1b/manim",
                "Animation engine for explanatory math videos, the original Manim project from 3Blue1Brown. This snapshot last saw a push on 2026-09-09.",
            ),
            (
                "Manim Community",
                "ManimCommunity/manim",
                "Community-maintained Python framework for creating mathematical animations, developed separately from the original 3Blue1Brown Manim.",
            ),
            (
                "Manim Slides",
                "jeertmans/manim-slides",
                "Tool for live presentations using Manim. This snapshot last saw a push on 2026-09-17.",
            ),
            (
                "Motion Canvas",
                "motion-canvas/motion-canvas",
                "TypeScript framework for visualising ideas with code, used to create animated videos programmatically. This snapshot last saw a push on 2026-07-02.",
            ),
            (
                "MoviePy",
                "zulko/moviepy",
                "Python library for video editing, including cuts, concatenations, titles, compositing, processing and custom effects. This snapshot last saw a push on 2026-08-26.",
            ),
            (
                "Remotion",
                "remotion-dev/remotion",
                "Framework for making videos programmatically with React. It is source-available under a custom Remotion licence rather than an OSI licence: the licence grants a free licence to individuals, non-profits and for-profit organisations with up to three employees, and requires a paid company licence for other for-profit organisations. GitHub reports no standard SPDX licence.",
            ),
            (
                "Revideo",
                "midrender/revideo",
                "TypeScript rendering engine for creating videos in code, with a headless render API and a React player for previewing scenes. The README says it borrows concepts from Remotion and Rive. This snapshot last saw a push on 2026-07-15. The project previously lived at redotvideo/revideo.",
            ),
            (
                "Theatre.js",
                "theatre-js/theatre",
                "Motion design editor for the web that can be used both programmatically and visually, including with THREE.js, HTML and SVG. This snapshot last saw a push on 2024-04-11.",
            ),
        ],
    ),
    (
        "Short-video automation",
        None,
        [
            (
                "AI YouTube Shorts Generator",
                "Anil-matcha/AI-Youtube-Shorts-Generator",
                "Open-source tool that takes a long-form YouTube video and, using LLM highlight detection and Whisper transcription, cuts vertical short clips. It relies on external model APIs. The project previously lived at SamurAIGPT/AI-Youtube-Shorts-Generator.",
            ),
            (
                "MoneyPrinterTurbo",
                "harry0703/MoneyPrinterTurbo",
                "Automation workflow that uses large AI models to generate a short video from a topic or keyword.",
            ),
            (
                "NarratoAI",
                "linyqh/NarratoAI",
                "Tool that uses large AI models to narrate and edit video in one workflow.",
            ),
            (
                "OpenCreator",
                "krillinai/OpenCreator",
                "Open-source AI workspace for creators that combines visual tools, reusable skills and agents for scripts, video, images, voice, translation and editing, and can run locally. The README says it was formerly known as KrillinAI.",
            ),
            (
                "short-video-maker",
                "gyoridavid/short-video-maker",
                "Tool that creates short videos for TikTok, Instagram Reels and YouTube Shorts. This snapshot last saw a push on 2025-06-21.",
            ),
            (
                "ShortGPT",
                "RayVentura/ShortGPT",
                "Experimental AI framework for automating YouTube Shorts and TikTok-style channels. This snapshot last saw a push on 2025-02-10.",
            ),
        ],
    ),
    (
        "Captions, subtitles and dubbing",
        None,
        [
            (
                "faster-whisper",
                "SYSTRAN/faster-whisper",
                "Faster Whisper transcription implementation that uses CTranslate2.",
            ),
            (
                "ffsubsync",
                "smacke/ffsubsync",
                "Tool that automatically synchronises subtitle files with a video. This snapshot last saw a push on 2026-07-24.",
            ),
            (
                "pyVideoTrans",
                "jianchang512/pyvideotrans",
                "Tool that translates a video from one language to another and embeds dubbing and subtitles.",
            ),
            (
                "Subtitle Edit",
                "SubtitleEdit/subtitleedit",
                "Subtitle editor for creating, timing and converting subtitle files.",
            ),
            (
                "VideoLingo",
                "Huanshere/VideoLingo",
                "Workflow for subtitle cutting, translation, alignment and dubbing.",
            ),
            (
                "Whisper",
                "openai/whisper",
                "General-purpose speech recognition model, described as robust speech recognition via large-scale weak supervision, often used to caption video. This snapshot last saw a push on 2026-08-31.",
            ),
            (
                "whisper.cpp",
                "ggml-org/whisper.cpp",
                "Port of OpenAI's Whisper model in C and C++.",
            ),
            (
                "WhisperX",
                "m-bain/whisperX",
                "Automatic speech recognition with word-level timestamps and diarization, built on Whisper.",
            ),
        ],
    ),
    (
        "FFmpeg, transcoding and media engines",
        None,
        [
            (
                "FFmpeg",
                "FFmpeg/FFmpeg",
                "Official GitHub mirror of the FFmpeg source, the core multimedia framework for recording, converting and streaming audio and video. GitHub reports no standard SPDX licence; LICENSE.md says most files are LGPL v2.1 or later, with some MIT or BSD-style files, and that the combination is LGPL.",
            ),
            (
                "ffmpeg-python",
                "kkroening/ffmpeg-python",
                "Python bindings for FFmpeg, with support for complex filter graphs. This snapshot last saw a push on 2022-07-11.",
            ),
            (
                "FFmpeg.wasm",
                "ffmpegwasm/ffmpeg.wasm",
                "FFmpeg for the browser, powered by WebAssembly. This snapshot last saw a push on 2025-09-17.",
            ),
            (
                "fluent-ffmpeg",
                "fluent-ffmpeg/node-fluent-ffmpeg",
                "Node.js fluent API for driving FFmpeg. The repository is archived. This snapshot last saw a push on 2025-05-22.",
            ),
            (
                "GPAC",
                "gpac/gpac",
                "Open-source tools for video streaming, transcoding, packaging and delivery.",
            ),
            (
                "HandBrake",
                "handbrake/HandBrake",
                "Open-source video transcoder. GitHub reports no standard SPDX licence; the licence file says most files are GPLv2, with some GPLv2-or-later files.",
            ),
            (
                "MLT",
                "mltframework/mlt",
                "Multimedia framework used as the editing engine in tools such as Shotcut and Kdenlive, which are listed in Awesome Craft Creative.",
            ),
            (
                "PyAV",
                "PyAV-Org/PyAV",
                "Pythonic bindings for FFmpeg's libraries.",
            ),
        ],
    ),
    (
        "Cutting and assembly",
        None,
        [
            (
                "auto-editor",
                "WyattBlue/auto-editor",
                "Command-line tool that automatically edits video and audio, most notably by cutting silent or quiet sections.",
            ),
            (
                "autocut",
                "mli/autocut",
                "Tool for cutting a video by editing its transcript in a text editor. This snapshot last saw a push on 2024-10-05.",
            ),
            (
                "Avidemux",
                "mean00/avidemux2",
                "Simple video editor for cutting, filtering and encoding. GitHub reports no standard SPDX licence; the tree includes a GPL-2.0 licence file.",
            ),
            (
                "LosslessCut",
                "mifi/lossless-cut",
                "Lossless video and audio editor for cutting, trimming and concatenating media without a full re-encode.",
            ),
            (
                "OpenCut",
                "OpenCut-app/OpenCut",
                "Open-source CapCut alternative for editing video in the browser. This snapshot last saw a push on 2026-09-24.",
            ),
            (
                "Pitivi",
                "pitivi/pitivi",
                "Non-linear video editor for the GNOME desktop. This GitHub repository is a mirror of the upstream GitLab project. GitHub reports no standard SPDX licence; the tree includes an LGPL licence file.",
            ),
        ],
    ),
    (
        "Screen recording and live production",
        None,
        [
            (
                "asciinema",
                "asciinema/asciinema",
                "Terminal session recorder, streamer and player.",
            ),
            (
                "Cap",
                "CapSoftware/Cap",
                "Open-source Loom alternative for screen recording, with local editing and shareable links, and optional self-hosting. GitHub reports no standard SPDX licence; the licence file says most of the tree is AGPL-3.0, with some camera crates under MIT.",
            ),
            (
                "CasparCG Server",
                "CasparCG/Server",
                "Windows and Linux software for playing out professional graphics, audio and video, used in broadcast and live production.",
            ),
            (
                "Kooha",
                "SeaDve/Kooha",
                "Screen recorder with a simple interface for capturing the screen.",
            ),
            (
                "OBS Studio",
                "obsproject/obs-studio",
                "Free and open-source software for live streaming and screen recording.",
            ),
            (
                "Owncast",
                "owncast/owncast",
                "Self-hosted live video streaming and chat server, so you can run your own live stream.",
            ),
            (
                "Restreamer",
                "datarhei/restreamer",
                "Self-hosted streaming server with a visual interface. This snapshot last saw a push on 2026-05-22.",
            ),
            (
                "ShareX",
                "ShareX/ShareX",
                "Free and open-source application for capturing or recording any area of the screen, with sharing and workflow tools.",
            ),
            (
                "SimpleScreenRecorder",
                "MaartenBaert/ssr",
                "Screen recorder for Linux. This snapshot last saw a push on 2026-08-14.",
            ),
        ],
    ),
    (
        "Motion graphics and animation runtimes",
        None,
        [
            (
                "gl-transitions",
                "gl-transitions/gl-transitions",
                "Open collection of GL Transitions, reusable WebGL transition effects for video and motion work. GitHub reports no standard SPDX licence; the tree includes an MIT licence file.",
            ),
            (
                "Lottie Player",
                "LottieFiles/lottie-player",
                "Lottie viewer and player packaged as a web component. The repository is archived. This snapshot last saw a push on 2026-04-08.",
            ),
            (
                "lottie-web",
                "airbnb/lottie-web",
                "Library for rendering After Effects animations natively on the web, Android, iOS and React Native. This snapshot last saw a push on 2024-11-19.",
            ),
            (
                "Rive Runtime",
                "rive-app/rive-runtime",
                "Low-level C++ runtime for Rive that loads .riv files, advances state machines and animations, and draws through an abstract renderer, with backends for Metal, Vulkan, D3D and OpenGL or WebGL.",
            ),
        ],
    ),
    (
        "Templates and starter kits",
        None,
        [
            (
                "GitHub Unwrapped",
                "remotion-dev/github-unwrapped",
                "Remotion project that turns a GitHub year in review into a video. GitHub reports no licence file. This snapshot last saw a push on 2026-04-06.",
            ),
            (
                "Remotion Audiogram template",
                "remotion-dev/template-audiogram",
                "Official Remotion template for making podcast video clips. GitHub reports no licence file.",
            ),
            (
                "Remotion Hello World template",
                "remotion-dev/template-helloworld",
                "Official starting point for a new Remotion project, used by npm init video. GitHub reports no licence file.",
            ),
            (
                "Remotion TikTok template",
                "remotion-dev/template-tiktok",
                "Official Remotion template for generating TikTok-style captions with whisper.cpp. GitHub reports no licence file.",
            ),
        ],
    ),
]

INTRO = {
    "Programmatic and code-based video": "Frameworks for writing a video in code, including React, TypeScript and Python tools. Remotion is source-available rather than OSI-licensed and is flagged in the entry text.\n",
    "Short-video automation": "Pipelines that turn a topic, script or long-form video into short clips, often by calling external speech, language or stock-media APIs. They are not the video generation models listed in Awesome Craft VideoGen.\n",
    "Captions, subtitles and dubbing": "Speech-to-text models and editors used to caption, time, translate or dub a video, including Whisper and tools built on it.\n",
    "FFmpeg, transcoding and media engines": "FFmpeg itself, language wrappers, a browser build, transcoders, a packaging toolkit, and the MLT framework used by several desktop editors listed in Awesome Craft Creative.\n",
    "Cutting and assembly": "Trimmers, silence cutters, transcript-based cutters and lighter editors that are not already listed as desktop NLEs in Awesome Craft Creative.\n",
    "Screen recording and live production": "Screen recorders, a self-hosted live-stream server, a restreaming server, a terminal recorder, and a broadcast playout server.\n",
    "Motion graphics and animation runtimes": "Libraries and runtimes for playing Lottie and Rive motion graphics, plus a collection of GL transitions. Desktop compositors such as Natron, Friction and Blender are listed in Awesome Craft Creative.\n",
    "Templates and starter kits": "Official Remotion starter templates and an example Remotion app. GitHub reports no licence file on these repositories, and Remotion itself uses a custom source-available licence.\n",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]

# Dashboard
o.append(
    f"""
## Dashboard

<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)

# Leaderboard
ranked = sorted(starred, key=lambda t: S[t[1]]["stars"], reverse=True)
top = ranked[:10]
max_stars = S[top[0][1]]["stars"] if top else 1

def bar(n):
    width = 20
    filled = max(1, round(n / max_stars * width)) if n else 0
    return "█" * filled

medals = {0: "🥇", 1: "🥈", 2: "🥉"}
o.append("\n### 🏆 Leaderboard\n")
o.append("Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n")
o.append("<table>")
o.append('<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>')
for i, t in enumerate(top):
    rank = medals.get(i, str(i + 1))
    stars = S[t[1]]["stars"]
    o.append(
        f'<tr><td align="center">{rank}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td>'
        f'<td align="right">{fact(k(stars))}</td><td><code>{bar(stars)}</code></td></tr>'
    )
o.append("</table>\n")

# Stars by category
o.append("\n### Stars by category\n")
o.append("These category totals are ESTIMATE sums of the per-repository FACT star counts.\n")
o.append("```mermaid")
o.append("pie showData")
o.append("    title Combined GitHub stars by category")
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    o.append(f'    "{n}" : {sub_stars}')
o.append("```\n")

# Licences
from collections import Counter

lc = Counter(LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"]) for t in tools)
badge_bits = []
for name, count in lc.most_common():
    label = name.replace("-", "--")
    badge_bits.append(f"![{name}](https://img.shields.io/badge/{U.quote(label)}-{count}-64748b?style=flat-square)")
o.append("### Licences\n")
o.append(" ".join(badge_bits) + "\n")
o.append(
    "These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
