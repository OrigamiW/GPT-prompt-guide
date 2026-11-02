# GPT的prompt指南 · 直接把话说清楚

减少惯用的对立句式、抽象包装和绕圈表达。

本分支的三个入口文件只包含这一类规则。

| 用法 | 文件 |
| --- | --- |
| 贴进当前对话 | [PROMPT.md](PROMPT.md) |
| 放进 ChatGPT 自定义指令 | [CHATGPT.md](CHATGPT.md) |
| 供 Codex 读取 | [AGENTS.md](AGENTS.md) |

[分类说明](prompts/01-direct-expression.md) · [ChatGPT 操作](docs/chatgpt.md) · [Codex 操作](docs/codex.md) · [返回完整合集](https://github.com/OrigamiW/GPT-prompt-guide/tree/main)

## 回答对比

两边文字均为编写的说明性示例。

![直接把话说清楚：回答对比](assets/comparisons/01-direct-expression.png)

**问题：** 帮我用两句话介绍这个功能：用户能设置提醒时间，也能暂停提醒。

**未加指令（示例）：**

这个功能不是简单地发送通知，而是围绕用户需求建立灵活的提醒机制。它不仅提供时间设置，更构建了一套可控的交互体验，让用户能够根据自己的节奏管理提醒。

**加入指令（示例）：**

用户可以设置提醒时间，系统会在指定时间发送通知，提醒用户处理相应事项。暂时不需要接收通知时，可以暂停提醒，减少当前任务中的打扰。

说明性改写示例。这里展示如何用两句话说明具体功能和操作结果。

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
