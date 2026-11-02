# GPT的prompt指南

这里整理了我给 GPT 的自定义指令，主要处理六类问题：表达绕圈、惯例性的防御、过早否定 idea、创新性比较不充分、数学从答案倒推，以及检查时凭空制造问题。

我希望回答把事情讲清楚：问什么就回答什么，结论有依据，步骤有来源。已经完成的工作要准确识别；确实存在的问题要完整指出。

## 直接使用

| 使用场景 | 打开哪个文件 | 怎么用 |
| --- | --- | --- |
| ChatGPT 日常使用 | [CHATGPT.md](CHATGPT.md) | 复制精简版到设置 → 个性化 → 自定义指令。 |
| 当前对话或具体任务 | [PROMPT.md](PROMPT.md) | 复制完整指令，再发送问题。 |
| Codex | [AGENTS.md](AGENTS.md) | 合并到个人或项目的 AGENTS.md，开启新会话。 |

Codex 使用普通 Markdown 文件保存这类规则。已经能使用 Codex，就可以直接添加，无需为这套指令额外安装插件。已有 AGENTS.md 时保留其中的项目规则，再合并需要的内容。具体位置与操作见 [Codex 使用说明](docs/codex.md)；ChatGPT 的操作见 [ChatGPT 使用说明](docs/chatgpt.md)。

## 按问题选择分支

main 保留完整合集。每个分类分支的 PROMPT.md、CHATGPT.md 和 AGENTS.md 都只放该类规则；README 说明用途并展示对应例子。需要多类规则时，可以合并所需内容。

| 分支 | 解决什么问题 |
| --- | --- |
| [main · 全部规则](https://github.com/OrigamiW/GPT-prompt-guide/tree/main) | 分类导航、完整指令与全部对比图。 |
| [01-direct-expression · 直接把话说清楚](https://github.com/OrigamiW/GPT-prompt-guide/tree/01-direct-expression) | 减少惯用的对立句式、抽象包装和绕圈表达。 |
| [02-scope-and-evidence · 把成果和依据写准确](https://github.com/OrigamiW/GPT-prompt-guide/tree/02-scope-and-evidence) | 用范围、条件和数据说明结果，减少无关的防御性结尾。 |
| [03-develop-ideas · 先把 idea 发展清楚](https://github.com/OrigamiW/GPT-prompt-guide/tree/03-develop-ideas) | 把想法发展成具体方案，说明新增价值与验证办法。 |
| [04-check-novelty · 认真检查创新性](https://github.com/OrigamiW/GPT-prompt-guide/tree/04-check-novelty) | 深入比较最接近的工作，判断差异及其实际意义。 |
| [05-forward-math · 从未知答案开始讲数学](https://github.com/OrigamiW/GPT-prompt-guide/tree/05-forward-math) | 从题目条件正向推导，解释每一步为什么会想到。 |
| [06-evidence-based-review · 检查真实问题，给出有依据的修改](https://github.com/OrigamiW/GPT-prompt-guide/tree/06-evidence-based-review) | 找出所有真实问题，避免虚构缺陷和同义改写式纠错。 |

## 加指令前后，回答会怎样变化

下面是同一问题的两种回答写法，用来说明每类指令希望调整什么。两边文字均为编写的示例；图片未记录实际模型测试。完整文字也保留在图片下方，方便复制和阅读。

### 直接把话说清楚

减少惯用的对立句式、抽象包装和绕圈表达。

![直接把话说清楚：未加指令与加入指令后的说明性对比](assets/comparisons/01-direct-expression.png)

<details>
<summary>查看文字版</summary>

**问题：** 帮我用两句话介绍这个功能：用户能设置提醒时间，也能暂停提醒。

**未加指令（示例）：**

这个功能不是简单地发送通知，而是围绕用户需求建立灵活的提醒机制。它不仅提供时间设置，更构建了一套可控的交互体验，让用户能够根据自己的节奏管理提醒。

**加入指令（示例）：**

用户可以设置提醒时间，系统会在指定时间发送通知，提醒用户处理相应事项。暂时不需要接收通知时，可以暂停提醒，减少当前任务中的打扰。

说明性改写示例。这里展示如何用两句话说明具体功能和操作结果。

</details>

[查看这类指令](prompts/01-direct-expression.md)

### 把成果和依据写准确

用范围、条件和数据说明结果，减少无关的防御性结尾。

![把成果和依据写准确：未加指令与加入指令后的说明性对比](assets/comparisons/02-scope-and-evidence.png)

<details>
<summary>查看文字版</summary>

**问题：** 固定测试集有 100 个文件。修改前成功解析 82 个，修改后 96 个。帮我写一段结果说明。

**未加指令（示例）：**

修改后成功解析了 96 个文件，结果有所提升。但这并不代表系统已经成熟，也不能说明它适用于所有场景，更不意味着已经具备行业领先水平。因此，我们仍然需要谨慎看待这次结果。

**加入指令（示例）：**

在同一组 100 个文件上，成功解析的文件数从 82 个增加到 96 个，成功率由 82% 提高到 96%，增加了 14 个百分点。修改后仍有 4 个文件解析失败。

数字为构造数据；14 个百分点按 96% − 82% 计算。对比展示如何用具体条件和数据说明结果。

</details>

[查看这类指令](prompts/02-scope-and-evidence.md)

### 先把 idea 发展清楚

把想法发展成具体方案，说明新增价值与验证办法。

![先把 idea 发展清楚：未加指令与加入指令后的说明性对比](assets/comparisons/03-develop-ideas.png)

<details>
<summary>查看文字版</summary>

**问题：** 我想做一个学习提醒工具，在用户中断后帮他接着学。先帮我发展这个想法。

**未加指令（示例）：**

学习提醒工具已经非常常见，很多产品都有通知和进度记录，所以这个方向的创新性可能不足。建议你先找到一个完全没有人做过的机制，否则继续实现的研究价值可能比较有限。

**加入指令（示例）：**

可以先解决一个具体问题：用户回来后，忘记自己停在哪里。

第一版记录上次完成的步骤，并在用户回来时显示下一步。先做一个能使用的原型，再比较普通提醒和带续学信息的提醒，观察用户恢复学习所需的时间。

这里提出的是待验证的设计方向与验证办法；没有对现有产品作完整检索。

</details>

[查看这类指令](prompts/03-develop-ideas.md)

### 认真检查创新性

深入比较最接近的工作，判断差异及其实际意义。

![认真检查创新性：未加指令与加入指令后的说明性对比](assets/comparisons/04-check-novelty.png)

<details>
<summary>查看文字版</summary>

**问题：** 我的方案用鼠标停顿判断用户是否卡住，再选择提示时机。正式检查创新性时，你会怎么比较？

**未加指令（示例）：**

鼠标行为分析和智能提示都已有研究，因此这个方案主要是在组合已有技术，创新性较弱。你可以加入更复杂的模型，或者换一个应用场景，让它与已有工作看起来更有区别。

**加入指令（示例）：**

先找最接近的行为识别和提示时机研究，核对它们怎样判断用户卡住、何时给提示，以及验证了什么。

再比较你的触发规则和实验目标。若差异是减少错误打断，就与现有规则比较错误打断次数和任务完成时间，检验差异是否有实际价值。

这是创新性检查流程的示例；具体创新性结论需要查阅相关原始研究后给出。

</details>

[查看这类指令](prompts/04-check-novelty.md)

### 从未知答案开始讲数学

从题目条件正向推导，解释每一步为什么会想到。

![从未知答案开始讲数学：未加指令与加入指令后的说明性对比](assets/comparisons/05-forward-math.png)

<details>
<summary>查看文字版</summary>

**问题：** X₁,…,Xₙ 独立同分布于 N(μ,σ²)，σ>0。怎样把样本均值标准化？

**未加指令（示例）：**

直接使用公式 Z=(X̄−μ)/(σ/√n)，它服从标准正态分布。样本均值的标准误是 σ/√n，所以分母使用这个式子，记住这一标准化公式，之后遇到题目直接代入即可。

**加入指令（示例）：**

标准化要先确定均值和方差。
E(X̄)=μ；由独立性，Var(X̄)=nσ²/n²=σ²/n。
因此减去 μ，再除以标准差 σ/√n。
又因为独立正态变量的线性组合仍为正态，所得 Z 服从 N(0,1)。

数学示例的变化在于补齐操作动机与分布依据。两个版本使用同一个标准化公式。

</details>

[查看这类指令](prompts/05-forward-math.md)

### 检查真实问题，给出有依据的修改

找出所有真实问题，避免虚构缺陷和同义改写式纠错。

![检查真实问题，给出有依据的修改：未加指令与加入指令后的说明性对比](assets/comparisons/06-evidence-based-review.png)

<details>
<summary>查看文字版</summary>

**问题：** 检查这句话是否正确：“若 X 与 Y 独立，且二者都有有限二阶矩，则 Cov(X,Y)=0。”

**未加指令（示例）：**

这句话还不够严谨，建议改成“在 X 与 Y 相互独立且二阶矩有限的条件下，二者的协方差为零”。这样的表达更加准确，也能避免读者对独立性和协方差之间的关系产生误解。

**加入指令（示例）：**

这句话正确，无需修改。

二阶矩有限保证这里涉及的期望存在。由独立性，E(XY)=E(X)E(Y)，代入 Cov(X,Y)=E(XY)−E(X)E(Y)，得到 0。原句的条件和结论已经完整。

原句正确。对比展示如何验证原内容，并避免把同义改写当成必要纠错。

</details>

[查看这类指令](prompts/06-evidence-based-review.md)

## 内容如何组织

- `PROMPT.md`：当前分支的完整指令。
- `CHATGPT.md`：可复制的 ChatGPT 版本。
- `AGENTS.md`：Codex 可以读取的指令文件。
- `prompts/`：按问题分类的原始文本。
- `docs/`：ChatGPT 与 Codex 的使用说明和官方来源。
- `examples/comparisons.json`：对比图的文字内容。
- `assets/comparisons/`：README 使用的 PNG 图片。
- `scripts/render_comparisons.py`：图片排版脚本。

指令根据日常使用中反复提出的要求整理。公开内容采用通用场景，不包含私人聊天记录。

## 更新图片

修改 `examples/comparisons.json` 后，安装 Python 的 Pillow，并准备支持中文的字体，运行：

```bash
python scripts/render_comparisons.py --font /path/to/chinese-font.ttf
```

具体命令参数以 `python scripts/render_comparisons.py --help` 为准。使用指令文件本身无需运行这个脚本。

配置说明核对于 2026-11-02，官方来源列在各使用说明末尾。
