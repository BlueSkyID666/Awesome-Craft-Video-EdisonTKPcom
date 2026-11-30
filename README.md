<div align="center">

# Awesome Craft Video [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.

<img src="assets/craft-video.svg" alt="Pixel-art workshop with a film-strip crate, a three-clip timeline and an encode meter board on a workbench, labelled CRAFT VIDEO" width="100%">

![Tools](https://img.shields.io/badge/tools-54-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-1.27M-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Video?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Video/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Video?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Video/commits/main)

</div>

Open-source tools can now cover a large part of a video-making workflow: programmatic and code-based video, short-video automation pipelines, captions and subtitles, FFmpeg and transcoding, cutting and assembly, screen recording and live playout, and motion-graphics runtimes. Desktop non-linear editors such as Shotcut, Kdenlive, OpenShot, Olive and Flowblade, and motion or animation apps such as Natron, Friction, OpenToonz, Synfig Studio, Pencil2D, Tahoma2D and Blender, are listed in Awesome Craft Creative, not here. AI video generation models and pipelines such as HunyuanVideo, Wan, LTX-Video, Open-Sora and CogVideoX are listed in Awesome Craft VideoGen. Image generation models are listed in Awesome Craft ImageGen. This list does not include piracy tools or DRM-bypass downloaders. Every GitHub entry below was checked on 2026-11-17. Check each project's licence before you use it. Remotion is source-available under a custom licence rather than an OSI licence, and for-profit organisations above a size threshold need a paid company licence; that case, and other mixed, custom, archived or unlicensed projects, are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [Programmatic and code-based video](#programmatic-and-code-based-video)
- [Short-video automation](#short-video-automation)
- [Captions, subtitles and dubbing](#captions-subtitles-and-dubbing)
- [FFmpeg, transcoding and media engines](#ffmpeg-transcoding-and-media-engines)
- [Cutting and assembly](#cutting-and-assembly)
- [Screen recording and live production](#screen-recording-and-live-production)
- [Motion graphics and animation runtimes](#motion-graphics-and-animation-runtimes)
- [Templates and starter kits](#templates-and-starter-kits)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">54</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">1.27M</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">142.2k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">32/54</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">11</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-17. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-17. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-17. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">1.27M</span>) and combined forks (<span class="ev-est">142.2k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (54 of 54 entries for stars, 54 of 54 for forks).
- Pushed in the last 30 days (<span class="ev-est">32/54</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-18. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.


### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>MoneyPrinterTurbo</b></td><td>Short-video automation</td><td align="right"><span class="ev-fact">144.1k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Whisper</b></td><td>Captions, subtitles and dubbing</td><td align="right"><span class="ev-fact">112.9k</span></td><td><code>████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>OpenCut</b></td><td>Cutting and assembly</td><td align="right"><span class="ev-fact">98.7k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Manim</b></td><td>Programmatic and code-based video</td><td align="right"><span class="ev-fact">96.6k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">5</td><td><b>OBS Studio</b></td><td>Screen recording and live production</td><td align="right"><span class="ev-fact">79.6k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">6</td><td><b>Remotion</b></td><td>Programmatic and code-based video</td><td align="right"><span class="ev-fact">73.8k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">7</td><td><b>FFmpeg</b></td><td>FFmpeg, transcoding and media engines</td><td align="right"><span class="ev-fact">67.4k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">8</td><td><b>whisper.cpp</b></td><td>Captions, subtitles and dubbing</td><td align="right"><span class="ev-fact">55.3k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">9</td><td><b>LosslessCut</b></td><td>Cutting and assembly</td><td align="right"><span class="ev-fact">46.1k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">10</td><td><b>Manim Community</b></td><td>Programmatic and code-based video</td><td align="right"><span class="ev-fact">42.6k</span></td><td><code>██████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Programmatic and code-based video" : 272017
    "Short-video automation" : 186195
    "Captions, subtitles and dubbing" : 282384
    "FFmpeg, transcoding and media engines" : 138212
    "Cutting and assembly" : 159871
    "Screen recording and live production" : 188340
    "Motion graphics and animation runtimes" : 37659
    "Templates and starter kits" : 1992
```

### Licences

![MIT](https://img.shields.io/badge/MIT-24-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-7-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-6-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-6-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-4-64748b?style=flat-square) ![LGPL-2.1](https://img.shields.io/badge/LGPL--2.1-2-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-2-64748b?style=flat-square) ![BSD-2-Clause](https://img.shields.io/badge/BSD--2--Clause-1-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-1-64748b?style=flat-square) ![Unlicense](https://img.shields.io/badge/Unlicense-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it to make or publish video. Remotion uses a custom source-available licence rather than an OSI licence, and companies that are not eligible for the free licence need a paid company licence. Some trees, including FFmpeg, HandBrake and Cap, use a mix of licences. Where GitHub reported no standard SPDX licence but a licence file in the tree could be read, the entry text names it. Official Remotion templates in this snapshot have no licence file on GitHub.

## Programmatic and code-based video

Frameworks for writing a video in code, including React, TypeScript and Python tools. Remotion is source-available rather than OSI-licensed and is flagged in the entry text.

- [Editly](https://github.com/mifi/editly) - Declarative command-line video editing tool and API. This snapshot last saw a push on 2025-02-20. Stale: last push 2025-05-12, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/mifi/editly?style=flat-square&label=%E2%AD%90)
- [Manim](https://github.com/3b1b/manim) - Animation engine for explanatory math videos, the original Manim project from 3Blue1Brown. This snapshot last saw a push on 2026-09-09. ![Stars](https://img.shields.io/github/stars/3b1b/manim?style=flat-square&label=%E2%AD%90)
- [Manim Community](https://github.com/ManimCommunity/manim) - Community-maintained Python framework for creating mathematical animations, developed separately from the original 3Blue1Brown Manim. ![Stars](https://img.shields.io/github/stars/ManimCommunity/manim?style=flat-square&label=%E2%AD%90)
- [Manim Slides](https://github.com/jeertmans/manim-slides) - Tool for live presentations using Manim. This snapshot last saw a push on 2026-09-17. ![Stars](https://img.shields.io/github/stars/jeertmans/manim-slides?style=flat-square&label=%E2%AD%90)
- [Motion Canvas](https://github.com/motion-canvas/motion-canvas) - TypeScript framework for visualising ideas with code, used to create animated videos programmatically. This snapshot last saw a push on 2026-07-02. ![Stars](https://img.shields.io/github/stars/motion-canvas/motion-canvas?style=flat-square&label=%E2%AD%90)
- [MoviePy](https://github.com/zulko/moviepy) - Python library for video editing, including cuts, concatenations, titles, compositing, processing and custom effects. This snapshot last saw a push on 2026-08-26. ![Stars](https://img.shields.io/github/stars/zulko/moviepy?style=flat-square&label=%E2%AD%90)
- [Remotion](https://github.com/remotion-dev/remotion) - Framework for making videos programmatically with React. It is source-available under a custom Remotion licence rather than an OSI licence: the licence grants a free licence to individuals, non-profits and for-profit organisations with up to three employees, and requires a paid company licence for other for-profit organisations. GitHub reports no standard SPDX licence. ![Stars](https://img.shields.io/github/stars/remotion-dev/remotion?style=flat-square&label=%E2%AD%90)
- [Revideo](https://github.com/midrender/revideo) - TypeScript rendering engine for creating videos in code, with a headless render API and a React player for previewing scenes. The README says it borrows concepts from Remotion and Rive. This snapshot last saw a push on 2026-07-15. The project previously lived at redotvideo/revideo. ![Stars](https://img.shields.io/github/stars/midrender/revideo?style=flat-square&label=%E2%AD%90)
- [Theatre.js](https://github.com/theatre-js/theatre) - Motion design editor for the web that can be used both programmatically and visually, including with THREE.js, HTML and SVG. This snapshot last saw a push on 2024-04-11. Stale: last push 2024-08-14, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/theatre-js/theatre?style=flat-square&label=%E2%AD%90)

## Short-video automation

Pipelines that turn a topic, script or long-form video into short clips, often by calling external speech, language or stock-media APIs. They are not the video generation models listed in Awesome Craft VideoGen.

- [AI YouTube Shorts Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator) - Open-source tool that takes a long-form YouTube video and, using LLM highlight detection and Whisper transcription, cuts vertical short clips. It relies on external model APIs. The project previously lived at SamurAIGPT/AI-Youtube-Shorts-Generator. ![Stars](https://img.shields.io/github/stars/Anil-matcha/AI-Youtube-Shorts-Generator?style=flat-square&label=%E2%AD%90)
- [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) - Automation workflow that uses large AI models to generate a short video from a topic or keyword. ![Stars](https://img.shields.io/github/stars/harry0703/MoneyPrinterTurbo?style=flat-square&label=%E2%AD%90)
- [NarratoAI](https://github.com/linyqh/NarratoAI) - Tool that uses large AI models to narrate and edit video in one workflow. ![Stars](https://img.shields.io/github/stars/linyqh/NarratoAI?style=flat-square&label=%E2%AD%90)
- [OpenCreator](https://github.com/krillinai/OpenCreator) - Open-source AI workspace for creators that combines visual tools, reusable skills and agents for scripts, video, images, voice, translation and editing, and can run locally. The README says it was formerly known as KrillinAI. ![Stars](https://img.shields.io/github/stars/krillinai/OpenCreator?style=flat-square&label=%E2%AD%90)
- [Orkas](https://github.com/Orkas-AI/Orkas) - Local-first desktop AI app whose built-in VideoStudio turns a brief or supplied footage into short videos with narration and captions. ![Stars](https://img.shields.io/github/stars/Orkas-AI/Orkas?style=flat-square&label=%E2%AD%90)
- [short-video-maker](https://github.com/gyoridavid/short-video-maker) - Tool that creates short videos for TikTok, Instagram Reels and YouTube Shorts. This snapshot last saw a push on 2025-06-21. Stale: last push 2025-06-21, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/gyoridavid/short-video-maker?style=flat-square&label=%E2%AD%90)
- [ShortGPT](https://github.com/RayVentura/ShortGPT) - Experimental AI framework for automating YouTube Shorts and TikTok-style channels. This snapshot last saw a push on 2025-02-10. Stale: last push 2025-02-10, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/RayVentura/ShortGPT?style=flat-square&label=%E2%AD%90)

## Captions, subtitles and dubbing

Speech-to-text models and editors used to caption, time, translate or dub a video, including Whisper and tools built on it.

- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) - Faster Whisper transcription implementation that uses CTranslate2. ![Stars](https://img.shields.io/github/stars/SYSTRAN/faster-whisper?style=flat-square&label=%E2%AD%90)
- [ffsubsync](https://github.com/smacke/ffsubsync) - Tool that automatically synchronises subtitle files with a video. This snapshot last saw a push on 2026-07-24. ![Stars](https://img.shields.io/github/stars/smacke/ffsubsync?style=flat-square&label=%E2%AD%90)
- [pyVideoTrans](https://github.com/jianchang512/pyvideotrans) - Tool that translates a video from one language to another and embeds dubbing and subtitles. ![Stars](https://img.shields.io/github/stars/jianchang512/pyvideotrans?style=flat-square&label=%E2%AD%90)
- [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) - Subtitle editor for creating, timing and converting subtitle files. ![Stars](https://img.shields.io/github/stars/SubtitleEdit/subtitleedit?style=flat-square&label=%E2%AD%90)
- [VideoLingo](https://github.com/Huanshere/VideoLingo) - Workflow for subtitle cutting, translation, alignment and dubbing. ![Stars](https://img.shields.io/github/stars/Huanshere/VideoLingo?style=flat-square&label=%E2%AD%90)
- [Whisper](https://github.com/openai/whisper) - General-purpose speech recognition model, described as robust speech recognition via large-scale weak supervision, often used to caption video. This snapshot last saw a push on 2026-08-31. ![Stars](https://img.shields.io/github/stars/openai/whisper?style=flat-square&label=%E2%AD%90)
- [whisper.cpp](https://github.com/ggml-org/whisper.cpp) - Port of OpenAI's Whisper model in C and C++. ![Stars](https://img.shields.io/github/stars/ggml-org/whisper.cpp?style=flat-square&label=%E2%AD%90)
- [WhisperX](https://github.com/m-bain/whisperX) - Automatic speech recognition with word-level timestamps and diarization, built on Whisper. ![Stars](https://img.shields.io/github/stars/m-bain/whisperX?style=flat-square&label=%E2%AD%90)

## FFmpeg, transcoding and media engines

FFmpeg itself, language wrappers, a browser build, transcoders, a packaging toolkit, and the MLT framework used by several desktop editors listed in Awesome Craft Creative.

- [FFmpeg](https://github.com/FFmpeg/FFmpeg) - Official GitHub mirror of the FFmpeg source, the core multimedia framework for recording, converting and streaming audio and video. GitHub reports no standard SPDX licence; LICENSE.md says most files are LGPL v2.1 or later, with some MIT or BSD-style files, and that the combination is LGPL. ![Stars](https://img.shields.io/github/stars/FFmpeg/FFmpeg?style=flat-square&label=%E2%AD%90)
- [ffmpeg-python](https://github.com/kkroening/ffmpeg-python) - Python bindings for FFmpeg, with support for complex filter graphs. This snapshot last saw a push on 2022-07-11. Stale: last push 2024-08-04, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/kkroening/ffmpeg-python?style=flat-square&label=%E2%AD%90)
- [FFmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) - FFmpeg for the browser, powered by WebAssembly. This snapshot last saw a push on 2025-09-17. ![Stars](https://img.shields.io/github/stars/ffmpegwasm/ffmpeg.wasm?style=flat-square&label=%E2%AD%90)
- [fluent-ffmpeg](https://github.com/fluent-ffmpeg/node-fluent-ffmpeg) - Node.js fluent API for driving FFmpeg. The repository is archived. This snapshot last saw a push on 2025-05-22. ![Stars](https://img.shields.io/github/stars/fluent-ffmpeg/node-fluent-ffmpeg?style=flat-square&label=%E2%AD%90)
- [GPAC](https://github.com/gpac/gpac) - Open-source tools for video streaming, transcoding, packaging and delivery. ![Stars](https://img.shields.io/github/stars/gpac/gpac?style=flat-square&label=%E2%AD%90)
- [HandBrake](https://github.com/handbrake/HandBrake) - Open-source video transcoder. GitHub reports no standard SPDX licence; the licence file says most files are GPLv2, with some GPLv2-or-later files. ![Stars](https://img.shields.io/github/stars/handbrake/HandBrake?style=flat-square&label=%E2%AD%90)
- [MLT](https://github.com/mltframework/mlt) - Multimedia framework used as the editing engine in tools such as Shotcut and Kdenlive, which are listed in Awesome Craft Creative. ![Stars](https://img.shields.io/github/stars/mltframework/mlt?style=flat-square&label=%E2%AD%90)
- [PyAV](https://github.com/PyAV-Org/PyAV) - Pythonic bindings for FFmpeg's libraries. ![Stars](https://img.shields.io/github/stars/PyAV-Org/PyAV?style=flat-square&label=%E2%AD%90)

## Cutting and assembly

Trimmers, silence cutters, transcript-based cutters and lighter editors that are not already listed as desktop NLEs in Awesome Craft Creative.

- [auto-editor](https://github.com/WyattBlue/auto-editor) - Command-line tool that automatically edits video and audio, most notably by cutting silent or quiet sections. ![Stars](https://img.shields.io/github/stars/WyattBlue/auto-editor?style=flat-square&label=%E2%AD%90)
- [autocut](https://github.com/mli/autocut) - Tool for cutting a video by editing its transcript in a text editor. This snapshot last saw a push on 2024-10-05. ![Stars](https://img.shields.io/github/stars/mli/autocut?style=flat-square&label=%E2%AD%90)
- [Avidemux](https://github.com/mean00/avidemux2) - Simple video editor for cutting, filtering and encoding. GitHub reports no standard SPDX licence; the tree includes a GPL-2.0 licence file. ![Stars](https://img.shields.io/github/stars/mean00/avidemux2?style=flat-square&label=%E2%AD%90)
- [LosslessCut](https://github.com/mifi/lossless-cut) - Lossless video and audio editor for cutting, trimming and concatenating media without a full re-encode. ![Stars](https://img.shields.io/github/stars/mifi/lossless-cut?style=flat-square&label=%E2%AD%90)
- [OpenCut](https://github.com/OpenCut-app/OpenCut) - Open-source CapCut alternative for editing video in the browser. This snapshot last saw a push on 2026-09-24. ![Stars](https://img.shields.io/github/stars/OpenCut-app/OpenCut?style=flat-square&label=%E2%AD%90)
- [Pitivi](https://github.com/pitivi/pitivi) - Non-linear video editor for the GNOME desktop. This GitHub repository is a mirror of the upstream GitLab project. GitHub reports no standard SPDX licence; the tree includes an LGPL licence file. ![Stars](https://img.shields.io/github/stars/pitivi/pitivi?style=flat-square&label=%E2%AD%90)

## Screen recording and live production

Screen recorders, a self-hosted live-stream server, a restreaming server, a terminal recorder, and a broadcast playout server.

- [asciinema](https://github.com/asciinema/asciinema) - Terminal session recorder, streamer and player. ![Stars](https://img.shields.io/github/stars/asciinema/asciinema?style=flat-square&label=%E2%AD%90)
- [Cap](https://github.com/CapSoftware/Cap) - Open-source Loom alternative for screen recording, with local editing and shareable links, and optional self-hosting. GitHub reports no standard SPDX licence; the licence file says most of the tree is AGPL-3.0, with some camera crates under MIT. ![Stars](https://img.shields.io/github/stars/CapSoftware/Cap?style=flat-square&label=%E2%AD%90)
- [CasparCG Server](https://github.com/CasparCG/Server) - Windows and Linux software for playing out professional graphics, audio and video, used in broadcast and live production. ![Stars](https://img.shields.io/github/stars/CasparCG/Server?style=flat-square&label=%E2%AD%90)
- [Kooha](https://github.com/SeaDve/Kooha) - Screen recorder with a simple interface for capturing the screen. ![Stars](https://img.shields.io/github/stars/SeaDve/Kooha?style=flat-square&label=%E2%AD%90)
- [OBS Studio](https://github.com/obsproject/obs-studio) - Free and open-source software for live streaming and screen recording. ![Stars](https://img.shields.io/github/stars/obsproject/obs-studio?style=flat-square&label=%E2%AD%90)
- [Owncast](https://github.com/owncast/owncast) - Self-hosted live video streaming and chat server, so you can run your own live stream. ![Stars](https://img.shields.io/github/stars/owncast/owncast?style=flat-square&label=%E2%AD%90)
- [Restreamer](https://github.com/datarhei/restreamer) - Self-hosted streaming server with a visual interface. This snapshot last saw a push on 2026-05-22. ![Stars](https://img.shields.io/github/stars/datarhei/restreamer?style=flat-square&label=%E2%AD%90)
- [ShareX](https://github.com/ShareX/ShareX) - Free and open-source application for capturing or recording any area of the screen, with sharing and workflow tools. ![Stars](https://img.shields.io/github/stars/ShareX/ShareX?style=flat-square&label=%E2%AD%90)
- [SimpleScreenRecorder](https://github.com/MaartenBaert/ssr) - Screen recorder for Linux. This snapshot last saw a push on 2026-08-14. ![Stars](https://img.shields.io/github/stars/MaartenBaert/ssr?style=flat-square&label=%E2%AD%90)

## Motion graphics and animation runtimes

Libraries and runtimes for playing Lottie and Rive motion graphics, plus a collection of GL transitions. Desktop compositors such as Natron, Friction and Blender are listed in Awesome Craft Creative.

- [gl-transitions](https://github.com/gl-transitions/gl-transitions) - Open collection of GL Transitions, reusable WebGL transition effects for video and motion work. GitHub reports no standard SPDX licence; the tree includes an MIT licence file. ![Stars](https://img.shields.io/github/stars/gl-transitions/gl-transitions?style=flat-square&label=%E2%AD%90)
- [Lottie Player](https://github.com/LottieFiles/lottie-player) - Lottie viewer and player packaged as a web component. The repository is archived. This snapshot last saw a push on 2026-04-08. ![Stars](https://img.shields.io/github/stars/LottieFiles/lottie-player?style=flat-square&label=%E2%AD%90)
- [lottie-web](https://github.com/airbnb/lottie-web) - Library for rendering After Effects animations natively on the web, Android, iOS and React Native. This snapshot last saw a push on 2024-11-19. Stale: last push 2025-09-01, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/airbnb/lottie-web?style=flat-square&label=%E2%AD%90)
- [Rive Runtime](https://github.com/rive-app/rive-runtime) - Low-level C++ runtime for Rive that loads .riv files, advances state machines and animations, and draws through an abstract renderer, with backends for Metal, Vulkan, D3D and OpenGL or WebGL. ![Stars](https://img.shields.io/github/stars/rive-app/rive-runtime?style=flat-square&label=%E2%AD%90)

## Templates and starter kits

Official Remotion starter templates and an example Remotion app. GitHub reports no licence file on these repositories, and Remotion itself uses a custom source-available licence.

- [GitHub Unwrapped](https://github.com/remotion-dev/github-unwrapped) - Remotion project that turns a GitHub year in review into a video. GitHub reports no licence file. This snapshot last saw a push on 2026-04-06. ![Stars](https://img.shields.io/github/stars/remotion-dev/github-unwrapped?style=flat-square&label=%E2%AD%90)
- [Remotion Audiogram template](https://github.com/remotion-dev/template-audiogram) - Official Remotion template for making podcast video clips. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/remotion-dev/template-audiogram?style=flat-square&label=%E2%AD%90)
- [Remotion Hello World template](https://github.com/remotion-dev/template-helloworld) - Official starting point for a new Remotion project, used by npm init video. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/remotion-dev/template-helloworld?style=flat-square&label=%E2%AD%90)
- [Remotion TikTok template](https://github.com/remotion-dev/template-tiktok) - Official Remotion template for generating TikTok-style captions with whisper.cpp. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/remotion-dev/template-tiktok?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source AI image generation models, UIs and pipelines.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source AI video generation models and pipelines, including HunyuanVideo, Wan, LTX-Video, Open-Sora, CogVideoX and similar projects.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Video&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Video&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
