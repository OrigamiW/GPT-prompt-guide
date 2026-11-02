# GPT的prompt指南 · 检查真实问题，给出有依据的修改

找出所有真实问题，避免虚构缺陷和同义改写式纠错。

本分支的三个入口文件只包含这一类规则。

| 用法 | 文件 |
| --- | --- |
| 贴进当前对话 | [PROMPT.md](PROMPT.md) |
| 放进 ChatGPT 自定义指令 | [CHATGPT.md](CHATGPT.md) |
| 供 Codex 读取 | [AGENTS.md](AGENTS.md) |

[分类说明](prompts/06-evidence-based-review.md) · [ChatGPT 操作](docs/chatgpt.md) · [Codex 操作](docs/codex.md) · [返回完整合集](https://github.com/OrigamiW/GPT-prompt-guide/tree/main)

## 回答对比

两边文字均为编写的说明性示例。

![检查真实问题，给出有依据的修改：回答对比](assets/comparisons/06-evidence-based-review.png)

**问题：** 检查这句话是否正确：“若 X 与 Y 独立，且二者都有有限二阶矩，则 Cov(X,Y)=0。”

**未加指令（示例）：**

这句话还不够严谨，建议改成“在 X 与 Y 相互独立且二阶矩有限的条件下，二者的协方差为零”。这样的表达更加准确，也能避免读者对独立性和协方差之间的关系产生误解。

**加入指令（示例）：**

这句话正确，无需修改。

二阶矩有限保证这里涉及的期望存在。由独立性，E(XY)=E(X)E(Y)，代入 Cov(X,Y)=E(XY)−E(X)E(Y)，得到 0。原句的条件和结论已经完整。

原句正确。对比展示如何验证原内容，并避免把同义改写当成必要纠错。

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
