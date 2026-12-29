---
name: gif-maker
description: 制作 GIF 动图：图片序列合成、视频截段转 GIF、单图弹跳、底部文字交替跳（跨年 6/7 式），表情档压到 950KB 内。主人要做 GIF/动图/表情包、跨年节日 GIF、把图或视频做成动图时用（制作GIF、做动图、表情包制作、gif maker）。与 x-gif-saver 配套：那个保存 X 上的，这个自己做。
---

# 制作 GIF（晚晴原创，2026-12-29 主人令与 x-gif-saver 配套）

## 四种做法
1. 图片序列合成：`python3 gifmaker.py frames <图片目录或通配> [输出.gif] [--fps 12] [--width 480] [--emoji]`
2. 视频截段转 GIF：`python3 gifmaker.py video <视频> [输出.gif] [--start 秒] [--dur 秒] [--emoji]`
3. 单图弹跳：`python3 gifmaker.py bounce <图片> [输出.gif] [--frames 24] [--height 60]`
4. 底部文字交替跳：`python3 gifmaker.py swap <图片> <文字A> <文字B> [输出.gif]`（跨年 2026/2027 式，文字原地交替不互换位置）

`--emoji` 表情档自动逐档降到 ≤950KB，微信/QQ/Telegram 可加。零第三方依赖（ffmpeg；单图动效用 Pillow）。

## 做法要点（实测经验）
- 人物/角色先出锚点图锁形象，再代码动画，不要逐帧 AI 生成（脸会漂）。
- 呆滞诡异风（如奶龙）：低帧率 6-8fps、像素化缩小再放大、动作幅度小而机械，不要流畅补帧。
- 数字/文字交替：原地交替显示，不要互换位置（互换会露出原图数字穿帮）。
- 交付真 .gif 文件发聊天附件，报体积尺寸；只要 GIF 不要视频不要微信版时照此。
- 验收亲眼看：抽帧拼接触表检查穿帮，再交付。
