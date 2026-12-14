# world.execute(me); — 四版同人 MV

Mili《world.execute(me);》非官方、非商业同人影像工程。四个版本使用同一条 60 fps 时间线。原画含 AI 生成内容，动画由 Canvas、OpenGL 与 GLSL 合成。

**在哔哩哔哩观看**　[海的另一端](https://www.bilibili.com/video/BV15xC9zTEAv/) · [双星](https://www.bilibili.com/video/BV1GUCXzYEQi/) · [ASTRA 双语歌词版](https://www.bilibili.com/video/BV1hQCXz8ELU/) · [ASTRA 对白版](https://www.bilibili.com/video/BV1jrCXzMENd/)

另有一组同曲作品，见 [全屏运行、代码叙事、机械兔双语、发条音乐盒四版源码与预览](orbit/)。这一组可以用 Python 独立渲染。

![海的另一端片名](docs/sea.jpg)

> 喂，听得见吗？<br>
> 听得见。还有海浪。<br>
> 那我把海寄给你。

## 从画面找到代码

| 版本 | 画面 | 入口 |
| --- | --- | --- |
| 海的另一端 | 两部电话、三枚邮票和一架飞向夕阳的纸飞机 | [镜头顺序](line/sequence.py) · [折纸](line/flight.py) · [渲染](line/render.py) |
| 双星 | 金蓝两条轨迹变成方程、花、蝶与星云 | [时间与颜色](nocturne/score.py) · [粒子](nocturne/points.glsl) · [渲染](nocturne/render.py) |
| ASTRA 双语歌词版 | 用聊天窗口和双语字幕讲一场没有回答的对话 | [构图与填色](duet/duet.js) · [字幕时间点](duet/phrasing.json) |
| ASTRA 对白版 | 用图鉴、对白和程序中的错误写出一段告别 | [章节](timeline.js) · [角色](dragon.js) · [渲染](render.mjs) |

[分镜与制作笔记](docs/direction.md) · [海边场景原画及提示词](line/art) · [角色原画及提示词](art/prompts.md) · [双星相遇](nocturne/joy.txt) · [双星告别](nocturne/release.txt)

| 双星 | ASTRA | 对白版尾声 |
| :---: | :---: | :---: |
| ![双星](docs/stars.jpg) | ![片名](docs/astra.jpg) | ![未读](docs/answer.jpg) |

## 先看 34 张预览

在 Windows、Node.js 24、Python 3.14 和 FFmpeg 8 上制作。采用 npm 锁文件。Python 建议在虚拟环境中安装依赖。请将 FFmpeg 和 FFprobe 放入 PATH。无须下载歌曲，也无须注册任何生成服务。

```powershell
npm ci
python -m pip install -r requirements.txt
npm test
python -X utf8 prepare.py --preview
```

在 `out/preview/` 查看结果。两版 ASTRA 各有 10 帧，两版 OpenGL 各有 7 帧。没有 OpenGL 4.3 的设备可运行 `python -X utf8 prepare.py --preview --canvas-only` 只看两版 ASTRA。生成的字体、缓存、示例字幕和预览目录已由 Git 忽略。

## 换成自己的音频和字幕

仓库不含原曲音频、完整歌词、译文或成片。保留逐帧低频、中频、高频和总强度数据，足够驱动画面。双语版、双星和海的另一端默认显示节拍示例。

1. 运行 `python -X utf8 prepare.py --template`，会在本机生成 `duet/words.local.json`，已有文件会保留。
2. 每行的 `spans` 对应英语分组，`zh` 是同一句的中文。请使用有权使用的文本，并保持每句分组数与 [phrasing.json](duet/phrasing.json) 的 `marks` 长度一致。程序检查时序和排字宽度。示例首句可以写成 `{"spans":["Can","you","hear","me?"],"zh":"听得见吗？"}`。
3. 运行 `python -X utf8 prepare.py --audio "my-recording.wav"`。仅在本机转成 48 kHz 双声道 AAC，按 12,740 帧补静音或裁尾。若录音开头有额外留白，请先对齐。更换曲目需要自行调整节拍、动作和频带数据。三份 SRT 会生成在 `duet/out/lyrics/`。

再次修改本地字幕或共享原画后，重新运行 `python -X utf8 prepare.py` 更新字形、共享文件和时间表。不会删除之前导入的音频。公开代码的音频入口经过简化，四版都从本地 AAC 读取，可单独渲染。

## 渲染成片

先按上节准备本地音频。以下四段命令相互独立，在项目根目录中任选。默认 H.264 NVENC，需要兼容的 NVIDIA 显卡和 FFmpeg 构建。两版 Canvas 支持在 PowerShell 中设置 `$env:ENC = 'x264'` 使用软件编码。每个目录的输出是 `out/master.mp4`，重新导出会替换同名文件。

```powershell
# 海的另一端
Push-Location line
python -X utf8 render.py --width 3840 --cq 18
Pop-Location

# 双星
Push-Location nocturne
python -X utf8 render.py --width 3840 --cq 18
Pop-Location

# ASTRA 双语歌词版
Push-Location duet
node render.mjs
Pop-Location

# ASTRA 对白版
node render.mjs
```

两版 OpenGL 可在各自目录先用 `python render.py --width 960 --begin 3600 --stop 3720 --file out/sample.mp4` 检查两秒片段。两版 Canvas 支持按章节缓存，单独渲染第 1 章用 `node render.mjs 0`，编号从 0 到 9。切换编码器宜用新的缓存目录。成片画幅 3840×2160，部分绘制原画的分辨率低于输出画幅。

## 来源与使用

- 音乐与录音归原权利人。请参阅 [Mili 官方原曲](https://www.bilibili.com/video/BV1ds411e7df) 及 [Mili 创作说明](https://projectmili.com/copyright-guidelines)。本项目含 AI 生成影像，无官方授权或合作关系。
- 创作参考 [Nyankomint 的提示词和分镜](https://github.com/Nyankomintsu/world-execute-me-lyric-mv) 和 [RedStoneMan 的同曲作品](https://www.bilibili.com/video/BV1ecywzxEMm/)。未打包参考视频或其原素材。
- [闪光检查脚本](qa/check_flash.py)来自 Nyankomint，保留[原 MIT 许可](qa/Nyankomintsu-LICENSE.txt)。执行示例为 `python qa/check_flash.py line/out/master.mp4`。部分镜头有明暗交替与旋转，请按自身情况观看。
- 字体由 Fontsource 安装，许可证随构建复制到本机 `fonts/`。第三方代码与字体的许可各自适用。仓库公开供阅读与学习，未另行授予整套作品的商业使用权。
