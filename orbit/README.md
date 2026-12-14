# world.execute(me);　代码与音乐盒

Mili《world.execute(me);》非官方、非商业同人 MV。按下 RUN 时，编辑器里的函数会占满整个画面。另一组镜头用机械兔、星星和发条音乐盒讲同一段故事。四个版本都按每秒 60 帧编排，共 12,741 帧，时长 3 分 32.35 秒。

![四版封面，左上全屏运行，右上代码叙事，左下机械兔双语，右下音乐盒](covers.jpg)

| 版本 | 参数 | 可以从哪里开始看 |
| --- | --- | --- |
| [全屏运行版](https://www.bilibili.com/video/BV1pgC9z7Ewo/) | `live` | [输入和补全](live_edit.py) · [八次点击与切换](live_plan.py) · [运行结果](live_show.py) |
| [代码叙事版](https://www.bilibili.com/video/BV1xwC9zXEtJ/) | `code` | [分镜](ion_score.py) · [绘制代码](script_ink.py) · [粒子形状](ion.vert) |
| [机械兔中英双语版](https://www.bilibili.com/video/BV1RyCXzNEht/) | `bilingual` | [为字幕调整的镜头](vocal_score.py) · [逐词高亮](vocal_overlay.py) |
| [发条音乐盒无字幕版](https://www.bilibili.com/video/BV12cC9zWEJQ/) | `original` | [镜头](score.py) · [机械兔与星星](cast.py) · [场景](world.py) · [光照](surface.glsl) |

## 先试播 10 秒

进入本目录。需要 Python 3.13、支持 OpenGL 4.3 的显卡和驱动、带 libx264 的 FFmpeg。以下在 Windows PowerShell 中运行，无须激活虚拟环境。若已单独下载本目录，跳过第一行。

```powershell
cd orbit
py -3.13 -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
& $py get_fonts.py
& $py render_mv.py
```

打开 `renders/live-0-600.mp4` 可以看到第一次书写、点击和运行。默认用 130 BPM 的合成脉冲驱动画面，输出 1280 × 720 的静音视频。字形从 Google Fonts 下载到本地 `tmp/`，脚本核对 SHA-256 后保存。渲染不调用生成式服务。

## 渲染其他片段

```powershell
& $py render_mv.py --version code --start 120 --duration 8 --width 1920
& $py render_mv.py --version bilingual --start 106 --duration 6
& $py render_mv.py --version original --start 16 --duration 5
& $py render_mv.py --version live --full --width 3840 --audio "D:\Music\track.flac" --out renders/live-full.mp4
```

最后一行请换成自己有权使用的本地音频。前面三行可以独立运行。文件名已存在时用 `--out` 指定新名称。显卡和 FFmpeg 支持 H.264 NVENC 时可加 `--nvenc`。3D 版显存紧张时先试 `--width 1280 --aa 1`。同一目录下请依次运行，各版本共用 `tmp/features.npy`。

- [音频分析](audio_features.py) 读取本地音频，计算瞬态、低中高频和总能量。使用 `--audio` 时输出包含 AAC 音轨，整体增益为 −3.4 dB。时长不足的部分补静音，超出时间线的部分截断。不同音源可能含不同长度的前导留白，原剪辑的第一拍约在 0.218 秒。
- [时间表](hits.json) 记录 16 个剪辑点。前两个分别在 5.303 秒和 7.144 秒。要改编辑器内容、补全菜单和键入速度，编辑 [live_plan.py](live_plan.py) 的 `body`、`hint` 和 `rows`。画面中的 JavaScript 是演出用文本，实际绘制由 Python 和 GLSL 完成。
- 跑过一次预览后，`& $py live_plan.py` 会导出 `tmp/live-schedule.json`。用 `& $py covers.py` 生成四张封面和拼图。封面采用 16∶9 构图，全屏运行版在 4∶3 展示时取左侧标题与按钮。

## 本地添加字幕

仓库只提供 [90 个分句和 395 个单词的时间点](timeline.json)，不分发原曲、原词或整套翻译。时间点参考 LRCLIB 条目 1039162，经听辨调整，连音处为估计。原始编号中 72 和 73 合入了前面的计数句。

运行 `& $py get_fonts.py --cjk`，在 `tmp/lyrics.json` 填写自己有权使用的内容。下例是为测试写的句子。

```json
{
  "0": {"en": "Every star finds a path", "cn": "每颗星都有自己的轨道"}
}
```

每个键对应时间表的 `i`。英文以空格分词，词数和该句的 `words` 数量一致。缺省的行不显示。除 `original` 外，其他三个版本渲染时会叠加所填字幕。`& $py vocal_lines.py` 可单独导出 `tmp/captions.srt`。

## 自检

```powershell
& $py check.py --draw
```

核验分句顺序、八次点击与切换，并为四个版本各绘制 126 个抽样画面。检查会把本地驱动信号重设为合成脉冲。下次运行 `render_mv.py --audio ...` 时会重建音频分析结果。

## 署名

音乐为 Mili《world.execute(me);》，收录于 [Miracle Milk](https://projectmili.com/miracle-milk)。本作含 AI 生成内容，使用程序生成几何体、镜头、粒子和文字动画。音乐及歌词权利归原权利人，相关使用请参阅 [Mili 创作指引](https://projectmili.com/copyright-guidelines)。视频含闪光与快速运动。

字体来自 Google Fonts 的 [Space Mono](https://github.com/google/fonts/tree/main/ofl/spacemono)、[Manrope](https://github.com/google/fonts/tree/main/ofl/manrope)、[Bodoni Moda](https://github.com/google/fonts/tree/main/ofl/bodonimoda)、[Anton](https://github.com/google/fonts/tree/main/ofl/anton) 与 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc)，各字体目录附有相应许可。
