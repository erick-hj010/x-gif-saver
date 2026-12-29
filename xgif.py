#!/usr/bin/env python3
"""保存 X GIF：帖子链接 -> 真 .gif（表情档≤950KB）+ 原片 MP4。
用法: python3 xgif.py <帖子链接或ID> [输出目录] [--hd]
原理: syndication 接口取媒体直链，ffmpeg 本地转码。零第三方依赖。
"""
import json, math, os, re, subprocess, sys, urllib.request


def _token(tweet_id):
    # X syndication 接口的 token 算法: ((id/1e15)*pi) 转36进制去掉0和点
    n = (int(tweet_id) / 1e15) * math.pi
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    ip = int(n); frac = n - ip
    s = ""
    while ip:
        s = digits[ip % 36] + s; ip //= 36
    s = s or "0"
    f = ""
    for _ in range(20):
        frac *= 36
        d = int(frac); f += digits[d]; frac -= d
        if frac == 0: break
    return re.sub(r"0+|\.", "", s + "." + f)

def fetch_media(tweet_id):
    url = f"https://cdn.syndication.twimg.com/tweet-result?id={tweet_id}&lang=en&token={_token(tweet_id)}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    out = []
    for m in data.get("mediaDetails", []):
        if m.get("type") in ("animated_gif", "video"):
            variants = [v for v in m.get("video_info", {}).get("variants", [])
                        if v.get("content_type") == "video/mp4"]
            if variants:
                best = max(variants, key=lambda v: v.get("bitrate", 0))
                out.append((m["type"], best["url"]))
    return data.get("text", ""), out

def to_gif(mp4, gif, hd=False):
    tiers = [(15,480,256)] if hd else [(12,320,128),(10,256,96),(8,200,64)]
    for fps,w,colors in tiers:
        vf = f"fps={fps},scale={w}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors={colors}[p];[b][p]paletteuse=dither=bayer"
        subprocess.run(["ffmpeg","-y","-v","error","-i",mp4,"-vf",vf,"-loop","0",gif],check=True)
        if hd or os.path.getsize(gif) <= 950*1024:
            break
    return os.path.getsize(gif)

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 1
    if "video.twimg.com" in sys.argv[1]:
        hd = "--hd" in sys.argv
        outdir = next((a for a in sys.argv[2:] if not a.startswith("--")), ".")
        os.makedirs(outdir, exist_ok=True)
        name = sys.argv[1].rsplit("/",1)[-1].split("?")[0]
        mp4 = os.path.join(outdir, name)
        req = urllib.request.Request(sys.argv[1], headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(mp4,"wb") as f:
            f.write(r.read())
        gif = mp4.rsplit(".",1)[0] + ".gif"
        print(f"{gif} {to_gif(mp4, gif, hd)//1024}KB")
        return 0
    m = re.search(r"(\d{10,})", sys.argv[1])
    if not m:
        print("没认出帖子ID"); return 1
    hd = "--hd" in sys.argv
    outdir = next((a for a in sys.argv[2:] if not a.startswith("--")), ".")
    os.makedirs(outdir, exist_ok=True)
    text, media = fetch_media(m.group(1))
    print(f"帖子: {text[:80]}")
    if not media:
        print("帖子里没有 GIF/视频"); return 1
    for i,(typ,url) in enumerate(media,1):
        name = url.rsplit("/",1)[-1].split("?")[0]
        mp4 = os.path.join(outdir, name)
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(mp4,"wb") as f:
            f.write(r.read())
        gif = mp4.rsplit(".",1)[0] + ".gif"
        size = to_gif(mp4, gif, hd)
        print(f"{i}. {typ} {gif} {size//1024}KB (原片 {mp4})")
    return 0

if __name__ == "__main__":
    sys.exit(main())
