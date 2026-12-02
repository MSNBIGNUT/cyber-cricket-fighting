# 赛博斗蛐蛐 🦗

同一片林间，两个 AI 各造了一个世界。两页都是单文件、双击就能跑的交互式 3D 网页，
拿来并排比较正合适。

| 选手 | 文件 | 主题 | 技术 | 体积 |
| --- | --- | --- | --- | --- |
| **A · Gemini** | [`gemini-linjian-zhihu.html`](gemini-linjian-zhihu.html) | 林间智屋 · Three.js AI 主题 3D 场景 | Three.js r128（cdnjs CDN） | 46 KB |
| **B · GPT** | [`gpt-songjian-laixin.html`](gpt-songjian-laixin.html) | 松间来信 · 林间小屋 | Three.js r186（内嵌） | 2.7 MB |

## 在线看

- 对战主页：<https://MSNBIGNUT.github.io/cyber-cricket-fighting/>
- 选手 A：<https://MSNBIGNUT.github.io/cyber-cricket-fighting/gemini-linjian-zhihu.html>
- 选手 B：<https://MSNBIGNUT.github.io/cyber-cricket-fighting/gpt-songjian-laixin.html>

## 两个版本做什么

**A · 林间智屋** — 暮色林间 / 晨曦微光 / 星夜萤火 / 智林幻境 四套氛围预设，
四个机位（全景俯瞰、小屋门廊、溪畔倒影、智核全景），加一个主题弹窗
「自然栖居 × 智能共生」。依赖 cdnjs 上的 three.js，所以打开时需要联网。

**B · 松间来信** — 清晨 / 黄昏 / 星夜三段天光，可拖拽环视、滚轮缩放、
自动巡游，带环境声开关和「林野手记」。three.js 与封面图全部内嵌在文件里，
断网也能直接打开。

## 目录

```
.
├── index.html                  # 对战入口页（本仓库新写）
├── gemini-linjian-zhihu.html   # 选手 A 原文件，未改动内容
├── gpt-songjian-laixin.html    # 选手 B 原文件，未改动内容
└── tools/check.py              # 本地 + 线上可用性自检
```

## 本地跑

直接双击 `index.html` 也行；想更接近线上环境，起个静态服务器：

```bash
python -m http.server 8000
# 然后打开 http://localhost:8000/
```

## 自检

```bash
python tools/check.py           # 检查文件、内部链接、线上三个 URL
SKIP_REMOTE=1 python tools/check.py   # 只跑本地部分
```

## 说明

两个 HTML 由 Gemini 与 GPT 分别一次生成，提交时只做了重命名，内容未改。
入口页 `index.html` 与自检脚本为仓库新写。
