# GPT的prompt指南 · 从未知答案开始讲数学

从题目条件正向推导，解释每一步为什么会想到。

本分支的三个入口文件只包含这一类规则。

| 用法 | 文件 |
| --- | --- |
| 贴进当前对话 | [PROMPT.md](PROMPT.md) |
| 放进 ChatGPT 自定义指令 | [CHATGPT.md](CHATGPT.md) |
| 供 Codex 读取 | [AGENTS.md](AGENTS.md) |

[分类说明](prompts/05-forward-math.md) · [ChatGPT 操作](docs/chatgpt.md) · [Codex 操作](docs/codex.md) · [返回完整合集](https://github.com/OrigamiW/GPT-prompt-guide/tree/main)

## 回答对比

两边文字均为编写的说明性示例。

![从未知答案开始讲数学：回答对比](assets/comparisons/05-forward-math.png)

**问题：** X₁,…,Xₙ 独立同分布于 N(μ,σ²)，σ>0。怎样把样本均值标准化？

**未加指令（示例）：**

直接使用公式 Z=(X̄−μ)/(σ/√n)，它服从标准正态分布。样本均值的标准误是 σ/√n，所以分母使用这个式子，记住这一标准化公式，之后遇到题目直接代入即可。

**加入指令（示例）：**

标准化要先确定均值和方差。
E(X̄)=μ；由独立性，Var(X̄)=nσ²/n²=σ²/n。
因此减去 μ，再除以标准差 σ/√n。
又因为独立正态变量的线性组合仍为正态，所得 Z 服从 N(0,1)。

数学示例的变化在于补齐操作动机与分布依据。两个版本使用同一个标准化公式。

## 其他分类

| 分支 | 解决什么问题 |
| --- | --- |
| [main · 全部规则](https://github.com/OrigamiW/GPT-prompt-guide/tree/main) | 分类导航、完整指令与全部对比图。 |
| [01-direct-expression · 直接把话说清楚](https://github.com/OrigamiW/GPT-prompt-guide/tree/01-direct-expression) | 减少惯用的对立句式、抽象包装和绕圈表达。 |
| [02-scope-and-evidence · 把成果和依据写准确](https://github.com/OrigamiW/GPT-prompt-guide/tree/02-scope-and-evidence) | 用范围、条件和数据说明结果，减少无关的防御性结尾。 |
| [03-develop-ideas · 先把 idea 发展清楚](https://github.com/OrigamiW/GPT-prompt-guide/tree/03-develop-ideas) | 把想法发展成具体方案，说明新增价值与验证办法。 |
| [04-check-novelty · 认真检查创新性](https://github.com/OrigamiW/GPT-prompt-guide/tree/04-check-novelty) | 深入比较最接近的工作，判断差异及其实际意义。 |
| [05-forward-math · 从未知答案开始讲数学](https://github.com/OrigamiW/GPT-prompt-guide/tree/05-forward-math) | 从题目条件正向推导，解释每一步为什么会想到。 |
| [06-evidence-based-review · 检查真实问题，给出有依据的修改](https://github.com/OrigamiW/GPT-prompt-guide/tree/06-evidence-based-review) | 找出所有真实问题，避免虚构缺陷和同义改写式纠错。 |
