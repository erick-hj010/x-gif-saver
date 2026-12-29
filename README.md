# x-gif-saver

保存 X（推特）上的 GIF 与视频。原创技能，给智能体用：用户给帖子链接，智能体代存。

X 把上传的 GIF 内部存成无声循环 MP4，普通下载器只给 .mp4，加不了微信/QQ/Telegram 动态表情。真 .gif 要本地解码重编码。

## 用法

智能体装上本技能后，把 X 帖子链接发给它，说「保存这个 GIF」即可。它会只读打开帖子取媒体直链，下载后本地转成真 .gif 交付。

手动跑也可以：

```bash
python3 xgif.py <video.twimg.com 直链> [输出目录] [--hd]
python3 xgif.py <帖子链接或ID> [输出目录] [--hd]
```

- 表情档：自动逐档降参数，压到 ≤950KB，可直接加微信/QQ/Telegram 动态表情
- `--hd` 高清档：收藏/发帖用
- 零第三方依赖，只需 ffmpeg

## 规矩

- 只读打开链接，不登录操作账号、不点赞关注转发
- 交付报体积与尺寸，表情档验 ≤950KB 再交付

## 说明

帖子链接模式走 X syndication 接口，部分数据中心出口会被 403 拦；直链模式不受影响。智能体代存时取直链走浏览器只读打开帖子。

原创，MIT。

## 配套：gif-maker（自己制作 GIF）

`gif-maker/` 是配套技能：图片序列合成、视频截段转 GIF、单图弹跳、底部文字交替跳（跨年 6/7 式），表情档同样压到 ≤950KB。

```bash
python3 gif-maker/gifmaker.py frames <图片目录> out.gif --emoji
python3 gif-maker/gifmaker.py video <视频> out.gif --start 0 --dur 3 --emoji
python3 gif-maker/gifmaker.py bounce <图片> out.gif
python3 gif-maker/gifmaker.py swap <图片> 2026 2027 out.gif
```

## 给 Muse 安装（照做即可）

1. 克隆本仓库到技能目录：`git clone https://github.com/erick-hj010/x-gif-saver ~/workspace/custom-skills/x-gif-saver`
2. 配套技能单独放：把仓库里的 `gif-maker/` 文件夹复制到 `~/workspace/custom-skills/gif-maker/`
3. 确认 ffmpeg 可用：`ffmpeg -version` 有输出即可；单图动效（bounce/swap）另需 Pillow：`pip install Pillow`
4. 验收：`python3 ~/workspace/custom-skills/gif-maker/gifmaker.py bounce <任意图片> /tmp/test.gif` 能出 GIF 文件即装好
5. 之后用户给 X 帖子链接说「保存 GIF」，或说「做个 GIF」，按对应 SKILL.md 执行
