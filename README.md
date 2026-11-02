# GPT的prompt指南 · 先把 idea 发展清楚

把想法发展成具体方案，说明新增价值与验证办法。

本分支的三个入口文件只包含这一类规则。

| 用法 | 文件 |
| --- | --- |
| 贴进当前对话 | [PROMPT.md](PROMPT.md) |
| 放进 ChatGPT 自定义指令 | [CHATGPT.md](CHATGPT.md) |
| 供 Codex 读取 | [AGENTS.md](AGENTS.md) |

[分类说明](prompts/03-develop-ideas.md) · [ChatGPT 操作](docs/chatgpt.md) · [Codex 操作](docs/codex.md) · [返回完整合集](https://github.com/OrigamiW/GPT-prompt-guide/tree/main)

## 回答对比

两边文字均为编写的说明性示例。

![先把 idea 发展清楚：回答对比](assets/comparisons/03-develop-ideas.png)

**问题：** 我想做一个学习提醒工具，在用户中断后帮他接着学。先帮我发展这个想法。

**未加指令（示例）：**

学习提醒工具已经非常常见，很多产品都有通知和进度记录，所以这个方向的创新性可能不足。建议你先找到一个完全没有人做过的机制，否则继续实现的研究价值可能比较有限。

**加入指令（示例）：**

可以先解决一个具体问题：用户回来后，忘记自己停在哪里。

第一版记录上次完成的步骤，并在用户回来时显示下一步。先做一个能使用的原型，再比较普通提醒和带续学信息的提醒，观察用户恢复学习所需的时间。

这里提出的是待验证的设计方向与验证办法；没有对现有产品作完整检索。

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
