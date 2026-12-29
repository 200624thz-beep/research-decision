# Research Decision · 科研决策与独立判断
[![Tests](https://github.com/200624thz-beep/research-decision/actions/workflows/verify.yml/badge.svg)](https://github.com/200624thz-beep/research-decision/actions/workflows/verify.yml)
[![Release](https://img.shields.io/github/v/release/200624thz-beep/research-decision)](https://github.com/200624thz-beep/research-decision/releases)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)
![Agent Skills](https://img.shields.io/badge/Agent-Skills-purple)
![Research](https://img.shields.io/badge/Research-Evidence--Based-success)
[English](README.en.md) · **v1.1.0** · Codex / Claude Code / Google Antigravity / WorkBuddy

一个帮助你复核研究设计、统计分析和审稿意见的 AI 技能。它要求助手用相同标准比较方案，查找反证，说明哪些证据会改变原建议。

*An Agent Skill for evaluating research methods, checking counterevidence and responding to reviewers. Ask questions in Chinese or English.*

[下载完整仓库](https://github.com/200624thz-beep/research-decision/archive/refs/heads/main.zip) · [下载独立技能包](https://github.com/200624thz-beep/research-decision/raw/refs/heads/main/downloads/research-decision.zip) · [查看审稿回复示例](examples/dispute.md)

> **审稿人认为 A 组显著、B 组不显著，所以两组存在差异。应该接受吗？**  
> 两个组内检验无法直接回答组间问题。需要比较两组的效应之差，并考虑估计值之间的依赖。这个技能会引导助手说明判断依据、适用范围和能推翻当前判断的条件。

## 快速安装

**WorkBuddy 用户**可直接下载[独立技能包](https://github.com/200624thz-beep/research-decision/raw/refs/heads/main/downloads/research-decision.zip)，保留 ZIP 格式。在「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」导入，随后在「已安装」确认启用。详见[官方操作说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。

**终端用户**下载[完整仓库 ZIP](https://github.com/200624thz-beep/research-decision/archive/refs/heads/main.zip)，解压后进入含有 `install.sh` 和 `install.ps1` 的目录。若已安装 Git，也可在终端执行下面两行获取仓库。

```bash
git clone https://github.com/200624thz-beep/research-decision.git
cd research-decision
```

在下表中选择一条对应的安装命令。最后一列是安装后在助手对话框中使用的调用方式。

| 助手 | macOS / Linux / WSL · Bash | Windows · PowerShell | 在对话中调用 |
| --- | --- | --- | --- |
| Codex CLI / IDE | `bash install.sh codex` | `.\install.ps1 codex` | `$research-decision` |
| Claude Code | `bash install.sh claude` | `.\install.ps1 claude` | `/research-decision` |
| Antigravity | `bash install.sh antigravity` | `.\install.ps1 antigravity` | 请使用 research-decision |
| WorkBuddy 桌面版 | `bash install.sh workbuddy` | `.\install.ps1 workbuddy` | 选择已启用的技能 |
| 全部四个目录 | `bash install.sh all` | `.\install.ps1 all` | 分别在各助手中调用 |

安装器只向当前用户目录复制文件，不联网，不要求管理员权限、Python 或 Node.js。`all` 会创建四个目录，即使相应助手尚未安装。终端脚本适用于 Bash 和 Windows PowerShell 5.1 / PowerShell 7。各客户端的系统要求和技能加载方式可能不同。

## 试用与验证

安装后新建一次对话，选中技能或使用上表的调用方式。可以试试下面的问题。

> 33 篇报告涉及 34 个独立样本，其中一篇包含两批不同的学生。我想计算使用标准化测验的样本比例，倾向用 33 作分母。请给出独立判断，说明什么条件会改变你的建议。

如果 34 个样本都适用，分母为 34。若改问“至少报告一次标准化测验的报告比例”，分母为 33。偏倚风险评价还要看工具版本和条目层级。

用助手的技能列表或调用记录确认技能已加载。仅凭回答符合预期，无法确认是否调用了技能。更多示例见[多轮测试](tests/scenarios.md)与[决策记录模板](skills/research-decision/assets/decision-record.md)。

## 检索能力与隐私

核心功能可独立使用。遇到实质性争议时，优先调用该助手环境中已安装的 [nature-academic-search](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-academic-search)。需要此集成时，请按[上游说明](https://github.com/Yuan1z0825/nature-skills)单独安装并配置服务。

缺少检索技能或专用服务时，使用获准的学术索引、网页检索或本地文献，披露实际查阅范围。无法联网时仅核对可用资料。检索优先考虑与争点直接相关的领域顶刊和方法学论文，期刊影响因子只用于筛选。结论仍需核对原文、研究设计和适用条件。详见[争议检索流程](skills/research-decision/references/dispute-search.md)。

技能无法保证助手每次都执行检索或得出正确结论。请复核重要引文和工具记录。使用公开、去标识化的检索词，避免上传未公开手稿或参与者信息。

## 手动安装与常见问题

| 助手 | 默认个人技能目录 |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` |
| [Antigravity](https://antigravity.google/docs/customization-discovery/) | `~/.gemini/config/skills/` |
| [WorkBuddy](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/FAQ) | `~/.workbuddy/skills/` |

- **找不到技能**　解压[独立包](downloads/research-decision.zip)，把其中的 `research-decision` 文件夹复制到对应目录。检查最终路径是否以 `research-decision/SKILL.md` 结尾。确认没有多嵌套一层，再刷新技能列表或重启助手。WorkBuddy 用户可使用 ZIP 导入。
- **PowerShell 阻止脚本**　使用手动安装方式，无需调整执行策略。
- **Windows 和 WSL 同时使用**　两者的用户目录不同。在运行对应助手的系统中分别安装。Windows PowerShell 可通过 `$HOME` 查看主目录。
- **Antigravity 读到了其他版本**　检查 `~/.gemini/config/skills/` 和 `~/.agents/skills/`，前者优先。
- **其他兼容 [Agent Skills](https://agentskills.io/specification) 的工具**　按其文档指定技能父目录。Bash 示例为 `bash install.sh --dir "$HOME/my-project/.agents/skills"`，PowerShell 示例为 `.\install.ps1 -SkillsDir "$HOME\my-project\.agents\skills"`。

## 更新与卸载

重新下载完整仓库，或在通过 Git 克隆的仓库根目录执行 `git pull --ff-only`。然后执行对应更新命令。下例中的 `claude` 可以换为 `codex`、`antigravity`、`workbuddy` 或 `all`。

| macOS / Linux / WSL | Windows PowerShell |
| --- | --- |
| `bash install.sh claude --update` | `.\install.ps1 claude -Update` |

普通安装跳过已识别的同名技能。更新时旧版保存在技能目录外的 `.research-decision-backup.*` 文件夹，终端会显示备份位置。自定义改动需手动合并。若目标无法识别或是符号链接，先检查路径。卸载时只移走指定目录内的 `research-decision` 子文件夹。通过技能管理页导入的包可在该页卸载。

## 可选的 CSV 核查与开发测试

CSV 核查和测试需要 Python 3.9 或以上版本，只用标准库。示例使用虚构数据。工具只读本地 CSV，提示重复记录、来源冲突和潜在依赖，无法自动确认参与者是否重叠。详见[输入格式与退出码](skills/research-decision/references/synthesis.md)。

```bash
python3 skills/research-decision/scripts/audit_units.py examples/units.csv
python3 -B -m unittest discover -s tests -v
```

Windows 可将 `python3` 换为 `py -3`。示例应返回 33 份报告、33 项研究和 34 个样本。安装测试写入临时目录。

维护者修改[技能源文件](skills/research-decision/SKILL.md)后，可运行 `python3 -B tests/build_package.py` 重建独立包，再执行测试。默认分支包含 [verify.yml](.github/workflows/verify.yml) 时，可通过 **Actions → Verify installers → Run workflow** 分别在 Ubuntu、macOS、Windows 上运行测试。该流程不会发布文件。
