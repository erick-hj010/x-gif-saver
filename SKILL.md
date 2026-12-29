---
name: x-gif-saver
description: 保存 X（推特）上的 GIF 与视频：晚晴代存，把 X 的循环 MP4 转成真 .gif（压到 950KB 内可做微信/QQ/Telegram 表情），或下载最高码率 HD MP4。主人给 X 帖子链接令保存 GIF/动图/视频、或要把视频转表情包时用（保存X GIF、X动图下载、视频转GIF、表情包、gif saver）。
---

# 保存 X GIF（晚晴自有，2026-12-26 主人令保存；2026-12-29 主人令去掉浏览器扩展部分，只保留晚晴代存）

## 背景
X 把上传的 GIF 内部存成无声循环 MP4，普通下载器只给 .mp4，加不了微信/QQ/Telegram 动态表情。真 .gif 要本地解码重编码。

## 晚晴代存
主人给帖子链接，晚晴用云浏览器只读打开取媒体直链（video.twimg.com 的 mp4），下载后本地 ffmpeg 转真 GIF 交付。查 X 放慢节奏、少翻页，防风控；不用主人手机浏览器。

## 转码（ffmpeg）
表情档（≤950KB，微信/QQ 用）：
ffmpeg -i in.mp4 -vf "fps=12,scale=320:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" -loop 0 out.gif
超 950KB 就降 fps 到 10、宽度到 256、颜色到 96 再转，逐档降到达标。
高清档（收藏/发帖用）：fps=15,scale=480:-1，max_colors=256。
视频帖子要原片：直接交付最高码率 MP4，不转 GIF。
短视频（≤12 秒）也可整段转 GIF，方法同上。

## 规矩
- 只读打开主人给的链接，不登录操作主人 X、不点赞关注转发。
- 交付文件发聊天附件，报体积与尺寸；表情档必须验 ≤950KB 再交付。
- 扒素材不预设版权审查，主人明说商用才提醒。

## 自家工具 xgif.py（2026-12-26 晚晴自写）
- 直链模式已实测通：`python3 xgif.py <video.twimg.com直链> [输出目录] [--hd]`，下载+转 GIF 一条命令，表情档自动逐档降到 ≤950KB。
- 帖子链接模式走 X syndication 接口，本机数据中心出口被 403 拦（2026-12-26 实测，fxtwitter/vxtwitter 同样被 Cloudflare 拦），暂不可用；取直链仍走云浏览器只读打开帖子，再喂直链模式。
