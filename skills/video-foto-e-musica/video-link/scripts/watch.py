#!/usr/bin/env python3
"""Download a video from a link (Instagram, TikTok, YouTube, X...), transcribe it
and extract keyframes so Claude can "watch" it.

Usage: python3 watch.py <url-or-file> [out_dir] [--cookies-from-browser chrome] [--gemini]
Needs: yt-dlp, ffmpeg, faster-whisper, numpy  (pip install yt-dlp faster-whisper numpy)

Output:
  transcript.txt  speech with timestamps
  frames/         regular frames (denser for short videos, max 40)
  cuts/           one frame at every scene change, file name = second of the cut
  audio.txt       loudness every 0.5 s, silences, music/beat estimate
  gemini.txt      only with --gemini and GEMINI_API_KEY set: Gemini watches the real
                  video with sound and describes it (the video is sent to Google)
  summary.json    metadata + counts
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def duration_of(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def extract_frames(video, out, dur):
    # Short videos get more frames: about 40 spread over the whole length, at most 2 per second.
    frames = out / "frames"
    frames.mkdir(exist_ok=True)
    fps = min(2.0, 40 / dur) if dur > 0 else 0.5
    run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(video), "-vf", f"fps={fps:.4f},scale=640:-2",
         "-frames:v", "40", str(frames / "frame_%03d.jpg")])
    return fps


def extract_cuts(video, out):
    # One frame per scene change, named by its second, so cuts and transitions are visible.
    cuts = out / "cuts"
    cuts.mkdir(exist_ok=True)
    # Hard cuts score ~0.3+; soft reels (zooms, slides) only ~0.1, so lower the bar if nothing is found.
    for thr in (0.3, 0.15, 0.08):
        for f in cuts.glob("cut_*.jpg"):
            f.unlink()
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf",
                            f"select='gt(scene,{thr})',showinfo,scale=640:-2", "-fps_mode", "vfr",
                            "-frames:v", "40", str(cuts / "cut_%03d.jpg")], capture_output=True, text=True, encoding="utf-8", errors="replace")
        times = [float(t) for t in re.findall(r"pts_time:([\d.]+)", r.stderr)]
        if len(times) >= 3:
            break
    files = sorted(cuts.glob("cut_*.jpg"))
    for f, t in zip(files, times):
        f.rename(cuts / f"cut_{t:07.2f}s.jpg")
    return times


def analyze_audio(video, out):
    import numpy as np
    sr = 16000
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", str(sr),
                        "-f", "s16le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    if x.size < sr:
        (out / "audio.txt").write_text("sem áudio\n", encoding="utf-8")
        return {"audio": False}
    win = sr // 2  # 0.5 s
    n = x.size // win
    rms = np.sqrt((x[: n * win].reshape(n, win) ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    lines = ["Volume a cada 0,5 s (dBFS; -60 = silêncio, -10 = alto):"]
    lines += [f"[{i * 0.5:6.1f}s] {d:6.1f} dB {'#' * max(0, int((d + 60) / 2))}" for i, d in enumerate(db)]

    silences, start = [], None
    for i, d in enumerate(db):
        if d < -45 and start is None:
            start = i
        elif d >= -45 and start is not None:
            if i - start >= 2:
                silences.append((start * 0.5, i * 0.5))
            start = None
    if start is not None and n - start >= 2:
        silences.append((start * 0.5, n * 0.5))
    lines.append("")
    lines.append("Silêncios (>= 1 s): " + (", ".join(f"{a:.1f}-{b:.1f}s" for a, b in silences) or "nenhum"))

    # Beat estimate: onset strength from 20 ms energy, then autocorrelation between 60 and 180 BPM.
    hop = sr // 50
    m = x.size // hop
    e = np.sqrt((x[: m * hop].reshape(m, hop) ** 2).mean(axis=1))
    onset = np.maximum(0, np.diff(e))
    bpm, strength = None, 0.0
    if onset.size > 200 and onset.std() > 0:
        o = (onset - onset.mean()) / onset.std()
        ac = np.correlate(o, o, mode="full")[o.size - 1:]
        lo, hi = int(50 * 60 / 180), int(50 * 60 / 60)
        lag = lo + int(np.argmax(ac[lo:hi]))
        strength = float(ac[lag] / ac[0])
        bpm = round(60 * 50 / lag)
    if bpm and strength > 0.15:
        lines.append(f"Batida provável: ~{bpm} BPM (força {strength:.2f}; acima de 0,3 = música marcada)")
    else:
        lines.append("Sem batida regular clara (fala, som ambiente ou música suave)")
    loud = [i * 0.5 for i in range(1, n) if db[i] - db[i - 1] > 12]
    lines.append("Subidas bruscas de volume (efeito, drop, corte): " + (", ".join(f"{t:.1f}s" for t in loud[:20]) or "nenhuma"))
    (out / "audio.txt").write_text("\n".join(lines), encoding="utf-8")
    return {"audio": True, "bpm": bpm, "beat_strength": round(strength, 2), "silences": len(silences)}


def gemini_watch(video, out):
    # Opt-in: sends the video to Google's Gemini API, which takes video with sound as input.
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        (out / "gemini.txt").write_text("GEMINI_API_KEY não definida; pulei.\n", encoding="utf-8")
        return False
    base = "https://generativelanguage.googleapis.com"
    data = Path(video).read_bytes()
    req = urllib.request.Request(f"{base}/upload/v1beta/files?key={key}", data=data, method="POST", headers={
        "X-Goog-Upload-Protocol": "raw", "Content-Type": "video/mp4"})
    f = json.loads(urllib.request.urlopen(req, timeout=300).read())["file"]
    for _ in range(60):  # wait until Google finishes processing the upload
        if f.get("state") == "ACTIVE":
            break
        time.sleep(3)
        f = json.loads(urllib.request.urlopen(f"{base}/v1beta/{f['name']}?key={key}", timeout=60).read())
    prompt = ("Assista este vídeo com áudio e descreva em português, por trechos com segundos: o que aparece, "
              "movimentos de câmera, cortes e transições, textos na tela, o que é falado, tom de voz, música "
              "(estilo, ritmo, quando muda) e efeitos sonoros. No fim, diga a ideia principal e o que prende a atenção.")
    body = {"contents": [{"parts": [{"file_data": {"mime_type": "video/mp4", "file_uri": f["uri"]}}, {"text": prompt}]}]}
    req = urllib.request.Request(f"{base}/v1beta/models/gemini-2.5-flash:generateContent?key={key}",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    resp = json.loads(urllib.request.urlopen(req, timeout=300).read())
    text = "".join(p.get("text", "") for p in resp["candidates"][0]["content"]["parts"])
    (out / "gemini.txt").write_text(text, encoding="utf-8")
    try:  # remove the upload from Google
        urllib.request.urlopen(urllib.request.Request(f"{base}/v1beta/{f['name']}?key={key}", method="DELETE"), timeout=60)
    except Exception:
        pass
    return True


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    url = args.pop(0)
    extra = []
    if "--cookies-from-browser" in args:
        i = args.index("--cookies-from-browser")
        extra = ["--cookies-from-browser", args[i + 1]]
        del args[i:i + 2]
    use_gemini = "--gemini" in args
    if use_gemini:
        args.remove("--gemini")
    out = Path(args[0] if args else "video-out").resolve()
    out.mkdir(parents=True, exist_ok=True)

    if Path(url).is_file():  # a video file the user sent
        video = Path(url).resolve()
    else:
        # yt-dlp from the same Python, so it works even when its .exe is not on PATH.
        run([sys.executable, "-m", "yt_dlp", *extra, "--no-playlist", "-f", "mp4/best", "-o", str(out / "video.%(ext)s"),
             "--write-info-json", "--write-thumbnail", url])
        video = next(p for p in out.iterdir()
                     if p.stem == "video" and p.suffix not in (".json", ".jpg", ".webp", ".png"))

    dur = duration_of(video)
    fps = extract_frames(video, out, dur)
    cut_times = extract_cuts(video, out)
    audio = analyze_audio(video, out)

    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(video), vad_filter=True)
    lines = [f"[{s.start:6.1f}s] {s.text.strip()}" for s in segments]
    (out / "transcript.txt").write_text("\n".join(lines), encoding="utf-8")

    gem = gemini_watch(video, out) if use_gemini else None

    meta = {}
    info_json = next(out.glob("*.info.json"), None)
    if info_json:
        raw = json.loads(info_json.read_text(encoding="utf-8"))
        meta = {k: raw.get(k) for k in ("title", "uploader", "description", "duration",
                                         "view_count", "like_count", "upload_date", "webpage_url")}
    (out / "summary.json").write_text(json.dumps(
        {"language": info.language, "duration_s": round(dur, 1), "meta": meta,
         "frames": len(list((out / "frames").glob("*.jpg"))), "frames_per_s": round(fps, 3),
         "cuts_at_s": [round(t, 2) for t in cut_times], "audio": audio, "gemini": gem},
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK -> {out}  (transcript.txt, frames/, cuts/, audio.txt, summary.json{', gemini.txt' if use_gemini else ''})")


if __name__ == "__main__":
    main()
