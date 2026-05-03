# Duomakeji Video Extractor

从多马科技（duomakeji.cc / duomakeji.cn）视频页面提取 m3u8 视频源地址的 OpenClaw Skill。

## 功能

自动从多马科技视频页面中提取 HLS 流媒体地址（m3u8），可直接用于下载或播放。

## 安装

### OpenClaw 用户

1. 下载 `duomakeji-video-extractor.skill`
2. 在 OpenClaw 中导入技能包

### 手动安装

将整个目录放入 `~/.openclaw/workspace/skills/`：

```bash
cp -r duomakeji-video-extractor ~/.openclaw/workspace/skills/
```

## 使用

发送多马科技视频链接给 QClaw，会自动提取视频源地址：

```
帮我提取这个视频的源地址：https://e.duomakeji.cc/s/5919dea1
```

也可以直接运行脚本：

```bash
python scripts/extract_video.py "https://e.duomakeji.cc/s/5919dea1"
```

## 提取后的操作

获取到的 m3u8 地址可用于：

```bash
# 直接用播放器打开
# VLC / PotPlayer → 打开网络流 → 粘贴地址

# 用 ffmpeg 下载为 MP4
ffmpeg -i "m3u8地址" -c copy output.mp4

# 用 yt-dlp 下载
yt-dlp "m3u8地址"
```

## 支持的域名

- `e.duomakeji.cc`
- `s.duomakeji.cn`

## License

MIT
