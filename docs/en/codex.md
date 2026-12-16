# Using the prompts in Codex

[English guide](../../README.en.md) · [简体中文](../codex.md)

## Choose where the rules apply

| Scope | Location |
| --- | --- |
| Personal defaults | `~/.codex/AGENTS.md`, or `AGENTS.md` in your configured `CODEX_HOME` |
| One project | `AGENTS.md` at the project root |
| Part of a project | `AGENTS.md` in the relevant subdirectory |

Edit the file in the environment where Codex runs. If you use WSL or a remote machine, its home directory may differ from the one on your desktop.

## Add instructions

1. Open the [English template](codex-instructions.md). Choose the sections you need.
2. Merge them into the appropriate `AGENTS.md`, preserving existing build, test and review requirements. Create the file if it is missing.
3. Start a fresh session in the project directory. For a cloud task, commit any project instructions the task needs before starting it.
4. Ask Codex to list the instruction files in effect and briefly describe the review rules. Then try a small task where you already know the correct result.

## Resolve conflicts

Codex reads personal defaults and then project instructions along the path to the working directory. More specific instructions take precedence within that path. A nonempty `AGENTS.override.md` takes precedence over `AGENTS.md` in the same directory.

If the result differs from what you expected, check the working directory, the active environment and any override files. Start a new session after making changes.

## References

[Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) · [Customization](https://learn.chatgpt.com/docs/customization/overview)
