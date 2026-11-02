# GPT的prompt指南 · 认真检查创新性

深入比较最接近的工作，判断差异及其实际意义。

本分支的三个入口文件只包含这一类规则。

| 用法 | 文件 |
| --- | --- |
| 贴进当前对话 | [PROMPT.md](PROMPT.md) |
| 放进 ChatGPT 自定义指令 | [CHATGPT.md](CHATGPT.md) |
| 供 Codex 读取 | [AGENTS.md](AGENTS.md) |

[分类说明](prompts/04-check-novelty.md) · [ChatGPT 操作](docs/chatgpt.md) · [Codex 操作](docs/codex.md) · [返回完整合集](https://github.com/OrigamiW/GPT-prompt-guide/tree/main)

## 回答对比

两边文字均为编写的说明性示例。

![认真检查创新性：回答对比](assets/comparisons/04-check-novelty.png)

**问题：** 我的方案用鼠标停顿判断用户是否卡住，再选择提示时机。正式检查创新性时，你会怎么比较？

**未加指令（示例）：**

鼠标行为分析和智能提示都已有研究，因此这个方案主要是在组合已有技术，创新性较弱。你可以加入更复杂的模型，或者换一个应用场景，让它与已有工作看起来更有区别。

**加入指令（示例）：**

先找最接近的行为识别和提示时机研究，核对它们怎样判断用户卡住、何时给提示，以及验证了什么。

再比较你的触发规则和实验目标。若差异是减少错误打断，就与现有规则比较错误打断次数和任务完成时间，检验差异是否有实际价值。

这是创新性检查流程的示例；具体创新性结论需要查阅相关原始研究后给出。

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
