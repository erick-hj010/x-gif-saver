#!/usr/bin/env python3
"""制作 GIF：图片序列/视频/单图动效 -> 真 .gif。原创，零第三方依赖（只需 ffmpeg，单图动效需 Pillow 可选）。
用法:
  python3 gifmaker.py frames <图片目录或通配> [输出.gif] [--fps 12] [--width 480] [--emoji]
  python3 gifmaker.py video <视频文件> [输出.gif] [--fps 12] [--width 480] [--start 0] [--dur 3] [--emoji]
  python3 gifmaker.py bounce <图片> [输出.gif] [--frames 24] [--height 60]   # 单图上下弹跳
  python3 gifmaker.py swap <图片> <文字A> <文字B> [输出.gif]               # 底部文字交替跳（跨年6/7式）
--emoji: 表情档，自动逐档降到 ≤950KB（微信/QQ/Telegram 可加）
"""
import glob, os, subprocess, sys

def run(cmd): subprocess.run(cmd, check=True)

def palette_gif(inp_args, out, fps, width, emoji):
    tiers = [(fps, width, 256)] if not emoji else [(12,320,128),(10,256,96),(8,200,64)]
    for f,w,c in tiers:
        vf = f"fps={f},scale={w}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors={c}[p];[b][p]paletteuse=dither=bayer"
        run(["ffmpeg","-y","-v","error",*inp_args,"-vf",vf,"-loop","0",out])
        if not emoji or os.path.getsize(out) <= 950*1024: break
    print(f"{out} {os.path.getsize(out)//1024}KB")

def opt(args, name, default):
    return args[args.index(name)+1] if name in args else default

def main():
    if len(sys.argv) < 3: print(__doc__); return 1
    mode, src, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    emoji = "--emoji" in args
    fps = int(opt(args,"--fps","12")); width = int(opt(args,"--width","480"))
    pos = [a for a in args if not a.startswith("--")]
    # 去掉选项值
    vals = {opt(args,n,None) for n in ("--fps","--width","--start","--dur","--frames","--height")}
    pos = [a for a in pos if a not in vals]
    if mode == "frames":
        files = sorted(glob.glob(src)) if any(c in src for c in "*?[") else \
            sorted(glob.glob(os.path.join(src,"*.png"))+glob.glob(os.path.join(src,"*.jpg")))
        if not files: print("没找到图片"); return 1
        lst = "/tmp/gifmaker_list.txt"
        with open(lst,"w") as f:
            for p in files: f.write(f"file '{os.path.abspath(p)}'\nduration {1/fps}\n")
            f.write(f"file '{os.path.abspath(files[-1])}'\n")
        out = pos[0] if pos else "out.gif"
        palette_gif(["-f","concat","-safe","0","-i",lst], out, fps, width, emoji)
    elif mode == "video":
        out = pos[0] if pos else "out.gif"
        inp = []
        if "--start" in args: inp += ["-ss", opt(args,"--start","0")]
        if "--dur" in args: inp += ["-t", opt(args,"--dur","3")]
        palette_gif([*inp,"-i",src], out, fps, width, emoji)
    elif mode in ("bounce","swap"):
        from PIL import Image, ImageDraw, ImageFont
        img = Image.open(src).convert("RGBA")
        frames = []
        if mode == "bounce":
            n = int(opt(args,"--frames","24")); h = int(opt(args,"--height","60"))
            out = pos[0] if pos else "bounce.gif"
            W,H = img.size
            import math
            for i in range(n):
                dy = int(abs(math.sin(i/n*math.pi*2))*h)
                canvas = Image.new("RGBA",(W,H+h),(0,0,0,0))
                canvas.paste(img,(0,h-dy),img); frames.append(canvas)
            frames[0].save(out,save_all=True,append_images=frames[1:],duration=int(1000/fps),loop=0)
        else:
            a,b = sys.argv[3], sys.argv[4]
            out = sys.argv[5] if len(sys.argv)>5 and not sys.argv[5].startswith("--") else "swap.gif"
            W,H = img.size; bar = max(60,H//8)
            try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", bar-16)
            except Exception: font = ImageFont.load_default()
            for i in range(16):
                canvas = Image.new("RGBA",(W,H+bar),(255,255,255,255))
                canvas.paste(img,(0,0),img)
                d = ImageDraw.Draw(canvas); txt = a if i%2==0 else b
                tw = d.textlength(txt,font=font)
                dy = -8 if i%4<2 else 0
                d.text(((W-tw)/2,H+8+dy),txt,fill=(30,30,30),font=font)
                frames.append(canvas)
            frames[0].save(out,save_all=True,append_images=frames[1:],duration=180,loop=0)
        print(f"{out} {os.path.getsize(out)//1024}KB")
    else:
        print(__doc__); return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
