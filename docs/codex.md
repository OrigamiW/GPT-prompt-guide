# 在 Codex 里使用

已经能使用 Codex，就可以把这些规则写进 `AGENTS.md`。它是普通 Markdown 文本文件，用记事本或代码编辑器都能修改。保存指令本身不需要额外安装插件。

## 放在哪里

| 希望在哪里生效 | 文件位置 |
| --- | --- |
| 当前机器上的个人默认偏好 | `~/.codex/AGENTS.md` |
| 当前代码项目 | 项目根目录的 `AGENTS.md` |
| 某个子目录里的任务 | 相应子目录的 `AGENTS.md` |

`~` 表示运行 Codex 的用户主目录。如果设置过 `CODEX_HOME`，全局文件应放在该目录。使用 WSL 或远程机器时，修改实际运行 Codex 的环境里的文件。

这套指令主要规定回答、研究讨论和检查方式，适合放进个人全局文件。项目文件继续保留构建命令、测试要求等项目约定。

## 怎么添加

1. 选择需要的分类分支，打开其中的 [`AGENTS.md`](../AGENTS.md)。需要全部规则时，使用 `main` 分支。
2. 找到目标位置的 `AGENTS.md`。文件已存在时，把所需规则合并进去，并保留现有项目约定；文件不存在时，新建同名文件，粘贴内容并保存。
3. 开启新的 Codex 会话。CLI 用户退出后，在目标项目目录重新运行 `codex`。
4. 发送：“列出本次加载的指令文件路径，并简要说明回答风格和检查规则。”

桌面应用提供 **Settings → Personalization** 入口，可编辑所选机器的个人 `AGENTS.md`。如果你使用云端仓库任务，把项目需要遵循的规则提交到该仓库的 `AGENTS.md`，再启动新任务。

## 规则如何叠加

Codex 先读取全局指令，再沿项目根目录到当前工作目录读取项目指令。路径越深的规则，在冲突时优先。同一目录有非空 `AGENTS.override.md` 时，它会取代该目录的 `AGENTS.md`。

配置后仍出现旧行为，先检查实际运行环境、当前目录和 `AGENTS.override.md`，然后重新启动会话。也可以用同一道题检查实际回答，例如让它检查一段本来就正确的代码，观察是否凭空添加问题。

## 官方依据

核对日期：2026-11-02。

- [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)：文件位置、读取顺序、覆盖规则、重新加载和验证。
- [Customization](https://learn.chatgpt.com/docs/customization/overview)：个人偏好与项目规则的用途。
- [ChatGPT desktop app settings](https://learn.chatgpt.com/docs/app/settings)：桌面应用的 Personalization 入口。

本页给出的选择分支、合并文件和示例检查流程，是针对本仓库的使用方法。
