# 对比图片

每张图都对应一个完整问题，左侧展示未加指令的示例回答，右侧展示按指令整理后的示例回答。图片中的文字来自 [comparisons.json](../../examples/comparisons.json)。这些内容用于解释指令希望改变的回答方式，属于编写的说明性示例。

修改 JSON 后，在仓库根目录运行：

```bash
python -m pip install Pillow
python scripts/render_comparisons.py --font /path/to/NotoSansCJKsc-Regular.otf
```

脚本自动换行、根据内容计算图片高度，并生成同名 PNG。`--font` 指向本机的中文字体；使用常见系统中文字体时也可以省略。数学符号使用系统中的 DejaVu Sans、Arial 或 Helvetica；需要指定时加上 `--latin-font /path/to/font.ttf`。

本次排版使用 [Noto Sans CJK 简体中文字体](https://github.com/notofonts/noto-cjk/tree/main/Sans/OTF/SimplifiedChinese) 和 Pillow 12.3.0。字体文件保存在本机，仓库只包含图片、示例文字和渲染脚本。
