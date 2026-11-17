#!/usr/bin/env python3
"""Fetch GitHub repo stats without the rate-limited REST API.

Prefers ungh.cc, repository HTML, commits Atom feeds, shields.io and
git ls-remote. Fetches READMEs from raw.githubusercontent.com.
"""
import csv
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
UA = "Awesome-Craft-Video-stats (https://github.com/EdisonTKPcom/Awesome-Craft-Video)"
OUT = ROOT / "stats.tsv"
JSON_OUT = ROOT / "stats.json"
REPOS = ['remotion-dev/remotion', 'motion-canvas/motion-canvas', 'midrender/revideo', '3b1b/manim', 'ManimCommunity/manim', 'mifi/editly', 'zulko/moviepy', 'theatre-js/theatre', 'jeertmans/manim-slides', 'harry0703/MoneyPrinterTurbo', 'RayVentura/ShortGPT', 'linyqh/NarratoAI', 'krillinai/OpenCreator', 'Anil-matcha/AI-Youtube-Shorts-Generator', 'gyoridavid/short-video-maker', 'openai/whisper', 'ggml-org/whisper.cpp', 'SYSTRAN/faster-whisper', 'm-bain/whisperX', 'SubtitleEdit/subtitleedit', 'smacke/ffsubsync', 'Huanshere/VideoLingo', 'jianchang512/pyvideotrans', 'FFmpeg/FFmpeg', 'handbrake/HandBrake', 'mltframework/mlt', 'ffmpegwasm/ffmpeg.wasm', 'PyAV-Org/PyAV', 'kkroening/ffmpeg-python', 'fluent-ffmpeg/node-fluent-ffmpeg', 'gpac/gpac', 'mifi/lossless-cut', 'OpenCut-app/OpenCut', 'WyattBlue/auto-editor', 'mean00/avidemux2', 'pitivi/pitivi', 'mli/autocut', 'obsproject/obs-studio', 'CapSoftware/Cap', 'ShareX/ShareX', 'owncast/owncast', 'asciinema/asciinema', 'SeaDve/Kooha', 'MaartenBaert/ssr', 'CasparCG/Server', 'datarhei/restreamer', 'airbnb/lottie-web', 'rive-app/rive-runtime', 'LottieFiles/lottie-player', 'gl-transitions/gl-transitions', 'remotion-dev/template-helloworld', 'remotion-dev/template-tiktok', 'remotion-dev/template-audiogram', 'remotion-dev/github-unwrapped']

def fetch(url, attempt=0, accept=None):
    headers = {"User-Agent": UA, "Accept": accept or "text/html,application/json;q=0.9,*/*;q=0.8"}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            return res.status, res.read(), dict(res.headers), res.geturl()
    except urllib.error.HTTPError as e:
        body = e.read()
        if e.code in (429, 403, 500, 502, 503, 504) and attempt < 6:
            wait = min(90, 5 * (2 ** attempt))
            print(f"retry {e.code} {url} in {wait}s", flush=True)
            time.sleep(wait)
            return fetch(url, attempt + 1, accept=accept)
        return e.code, body, dict(e.headers), url
    except Exception as e:
        if attempt < 5:
            wait = min(40, 3 * (2 ** attempt))
            print(f"retry error {e} {url} in {wait}s", flush=True)
            time.sleep(wait)
            return fetch(url, attempt + 1, accept=accept)
        return 0, str(e).encode(), {}, url


def parse_repo_html(html: str):
    m = re.search(
        r'<script type="application/json" data-target="react-app.embeddedData">(.*?)</script>',
        html,
        re.S,
    )
    if not m:
        archived = bool(re.search(r"This repository has been archived", html, re.I))
        return {"archived": archived} if archived else None
    try:
        payload = json.loads(m.group(1)).get("payload") or {}
    except json.JSONDecodeError:
        return None
    about = payload.get("sidebarAbout") or {}
    repo = about.get("repo") or {}
    license_info = repo.get("license") or {}
    return {
        "stars": about.get("stargazerCount"),
        "forks": about.get("forksCount"),
        "archived": bool(repo.get("isArchived")),
        "lic": license_info.get("spdxId") or ("none" if repo else None),
        "lic_name": license_info.get("name") or "",
        "description": about.get("description") or "",
        "is_private": bool(repo.get("isPrivate")),
        "is_mirror": bool(repo.get("isMirror")),
        "is_fork": bool(repo.get("isFork")),
        "default_branch": (repo.get("defaultBranchRef") or {}).get("name")
        or payload.get("refInfo", {}).get("name")
        or "",
    }


def last_push_from_atom(xml_bytes: bytes):
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        return ""
    ns = {"a": "http://www.w3.org/2005/Atom"}
    updated = root.findtext("a:updated", default="", namespaces=ns) or ""
    if not updated:
        entry = root.find("a:entry", ns)
        if entry is not None:
            updated = entry.findtext("a:updated", default="", namespaces=ns) or ""
    return updated[:10]


def language_from_shields(repo: str):
    status, body, _, _ = fetch(f"https://img.shields.io/github/languages/top/{repo}.json", accept="application/json")
    if status != 200:
        return "none"
    try:
        data = json.loads(body.decode())
    except Exception:
        return "none"
    name = (data.get("name") or "").strip()
    msg = (data.get("message") or "").strip().lower()
    if not name or name.lower() in {"none", "unknown", "not found", "invalid", "error"}:
        return "none"
    if msg in {"not found", "invalid", "error", "none"}:
        return "none"
    lang = name
    if lang.lower() == "language" or "%" in lang:
        lang = data.get("message") or "none"
    if lang.lower() in {"not found", "invalid", "error", "none"}:
        return "none"
    return lang


def license_from_shields(repo: str):
    status, body, _, _ = fetch(f"https://img.shields.io/github/license/{repo}.json", accept="application/json")
    if status != 200:
        return None
    try:
        data = json.loads(body.decode())
    except Exception:
        return None
    # typically message is the SPDX id, e.g. MIT
    msg = (data.get("message") or "").strip()
    if not msg or msg.lower() in {"not found", "unknown", "error", "invalid", "none"}:
        return None
    return msg


def exists_ls_remote(url: str) -> bool:
    try:
        r = subprocess.run(
            ["git", "ls-remote", url, "HEAD"],
            capture_output=True,
            text=True,
            timeout=45,
        )
        return r.returncode == 0 and bool(r.stdout.strip())
    except Exception:
        return False


def title_lang(lang: str) -> str:
    if not lang or lang == "none":
        return "none"
    special = {
        "javascript": "JavaScript",
        "typescript": "TypeScript",
        "c++": "C++",
        "c#": "C#",
        "objective-c": "Objective-C",
        "objective-c++": "Objective-C++",
        "c": "C",
        "go": "Go",
        "css": "CSS",
        "html": "HTML",
        "php": "PHP",
        "vue": "Vue",
        "scss": "SCSS",
        "qml": "QML",
        "emacs lisp": "Emacs Lisp",
        "common lisp": "Common Lisp",
        "f#": "F#",
        "g-code": "G-code",
        "open scad": "OpenSCAD",
        "openscad": "OpenSCAD",
        "abap": "ABAP",
        "apex": "Apex",
        "cds": "CDS",
        "cap cds": "CDS",
        "shaderlab": "ShaderLab",
        "powershell": "PowerShell",
        "shell": "Shell",
        "kotlin": "Kotlin",
        "dart": "Dart",
        "rust": "Rust",
        "ruby": "Ruby",
        "swift": "Swift",
        "jupyter notebook": "Jupyter Notebook",
        "mustache": "Mustache",
    }
    key = lang.lower()
    if key in special:
        return special[key]
    return lang[:1].upper() + lang[1:] if lang.islower() else lang


def fetch_readme(repo: str, branch: str):
    candidates = []
    if branch:
        candidates.append(branch)
    candidates += ["HEAD", "main", "master", "release", "trunk", "dev"]
    seen = set()
    for ref in candidates:
        if ref in seen:
            continue
        seen.add(ref)
        for name in ("README.md", "README.MD", "readme.md", "README", "README.rst", "README.txt", "README.adoc"):
            status, body, _, _ = fetch(f"https://raw.githubusercontent.com/{repo}/{ref}/{name}")
            if status == 200 and body:
                text = body.decode("utf-8", "replace")
                if text.startswith("404") and len(text) < 40:
                    continue
                return text[:8000], ref, name
    return "", "", ""


def ungh(repo: str):
    status, body, _, final = fetch(f"https://ungh.cc/repos/{repo}", accept="application/json")
    if status != 200:
        return {}
    try:
        data = (json.loads(body.decode()).get("repo") or {})
    except Exception:
        return {}
    return {
        "stars": data.get("stars"),
        "forks": data.get("forks"),
        "description": data.get("description") or "",
        "default_branch": data.get("defaultBranch") or "",
        "ungh_pushed": (data.get("pushedAt") or "")[:10],
        "ungh_final": final,
    }


def fetch_repo(repo: str):
    row = {
        "requested": repo,
        "full": repo,
        "stars": None,
        "forks": None,
        "lic": "none",
        "lic_name": "",
        "lang": "none",
        "pushed": "",
        "archived": False,
        "description": "",
        "exists": False,
        "source": "",
        "error": "",
        "final_url": "",
        "readme_head": "",
        "default_branch": "",
        "is_fork": False,
    }
    row["exists"] = exists_ls_remote(f"https://github.com/{repo}.git")
    u = ungh(repo)
    if u:
        row.update({k: v for k, v in u.items() if k in ("stars", "forks", "description", "default_branch")})
        row["ungh_pushed"] = u.get("ungh_pushed", "")
        row["source"] = "ungh"
    status, body, _, final = fetch(f"https://github.com/{repo}")
    row["final_url"] = final
    if "/github.com/" in (final or ""):
        # capture canonical owner/repo if redirected
        m = re.search(r"github\.com/([^/]+/[^/?#]+)", final)
        if m:
            row["full"] = m.group(1).removesuffix(".git")
    if status == 200:
        parsed = parse_repo_html(body.decode("utf-8", "replace"))
        if parsed:
            if parsed.get("stars") is not None:
                row["stars"] = parsed["stars"]
            if parsed.get("forks") is not None:
                row["forks"] = parsed["forks"]
            if parsed.get("lic"):
                row["lic"] = parsed["lic"]
            if parsed.get("lic_name"):
                row["lic_name"] = parsed["lic_name"]
            if parsed.get("description") and not row.get("description"):
                row["description"] = parsed["description"]
            row["archived"] = bool(parsed.get("archived"))
            row["is_fork"] = bool(parsed.get("is_fork"))
            if parsed.get("default_branch"):
                row["default_branch"] = parsed["default_branch"]
            row["source"] = (row["source"] + "+html").strip("+")
        else:
            if "This repository has been archived" in body.decode("utf-8", "replace"):
                row["archived"] = True
            row["error"] = (row["error"] + " no embedded json").strip()
    else:
        row["error"] = (row["error"] + f" html {status}").strip()

    if not row["lic"] or row["lic"] in ("none", None):
        lic = license_from_shields(repo)
        if lic:
            row["lic"] = lic
            row["source"] += "+shields-lic"

    status, atom, _, _ = fetch(f"https://github.com/{repo}/commits.atom", accept="application/atom+xml")
    if status == 200:
        row["pushed"] = last_push_from_atom(atom)
    else:
        row["error"] = (row["error"] + f" atom {status}").strip()
        if row.get("ungh_pushed"):
            row["pushed"] = row["ungh_pushed"]
    row["lang"] = title_lang(language_from_shields(repo))
    if row["lic"] in (None, "", "NOASSERTION"):
        row["lic"] = row["lic"] or "none"
    readme, ref, name = fetch_readme(repo, row.get("default_branch") or "")
    if readme:
        row["readme_head"] = readme
        row["readme_ref"] = f"{ref}:{name}"
    if row["lic"] in (None, ""):
        row["lic"] = "none"
    return row


def main():
    rows = []
    missing = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(fetch_repo, repo): repo for repo in REPOS}
        for i, fut in enumerate(as_completed(futs), 1):
            repo = futs[fut]
            try:
                row = fut.result()
            except Exception as e:
                row = {"requested": repo, "full": repo, "stars": None, "forks": None, "lic": "none",
                       "lang": "none", "pushed": "", "archived": False, "exists": False, "error": str(e),
                       "description": "", "readme_head": "", "final_url": "", "is_fork": False, "default_branch": ""}
            print(
                f"[{i}/{len(REPOS)}] {row['full']}\tstars={row['stars']}\tforks={row['forks']}\tlic={row['lic']}\t"
                f"lang={row['lang']}\tpushed={row['pushed']}\tarchived={row['archived']}\t"
                f"exists={row['exists']}\tfork={row.get('is_fork')}\tfinal={row.get('final_url')}\t"
                f"err={row['error']}",
                flush=True,
            )
            rows.append(row)
            if not row["exists"] or row["stars"] is None:
                missing.append(repo)

    rows.sort(key=lambda r: r["requested"].lower())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        for row in rows:
            stars = row["stars"] if row["stars"] is not None else ""
            forks = row["forks"] if row["forks"] is not None else ""
            w.writerow(
                [
                    row["requested"],
                    stars,
                    forks,
                    row["lic"] or "none",
                    row["lang"] or "none",
                    row["pushed"],
                    "1" if row["archived"] else "0",
                ]
            )
    slim = []
    for row in rows:
        r = dict(row)
        r["readme_head"] = (r.get("readme_head") or "")[:8000]
        slim.append(r)
    JSON_OUT.write_text(json.dumps({"rows": slim, "missing": missing}, indent=2) + "\n")
    print(f"\nwrote {OUT} ({len(rows)} rows, {len(missing)} missing/incomplete: {missing})", flush=True)


if __name__ == "__main__":
    main()
