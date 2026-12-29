# Research Decision · 科研决策与独立判断

**v1.1.0** · Codex · Claude Code · Google Antigravity · WorkBuddy

用同一套标准比较科研方案。遇到质疑时查找正反证据，指出哪些事实足以改变判断。适用于研究设计、统计方法、系统综述、Meta 分析、结果解释和审稿回复。支持中文和英文提问。

*Evidence-based research decisions across AI assistants. Challenge assumptions, check counterevidence and explain when a recommendation should change.*

## 选择安装方式

- **WorkBuddy 用户**可直接打开 [独立技能包](downloads/research-decision.zip)，点击 GitHub 的下载按钮，保持 ZIP 格式。在「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」中导入，然后在「已安装」里确认启用。参见[官方安装指南](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。
- **终端用户**在 GitHub 仓库首页点击 **Code → Download ZIP**，解压整个仓库。在能看见 `install.sh` 和 `install.ps1` 的目录打开终端。从下表中选一条命令执行。已用 Git 克隆的用户直接进入仓库根目录。
- **手动安装**可解压[独立技能包](downloads/research-decision.zip)，将里面的 `research-decision` 文件夹复制到下表指定的技能目录。最终路径应以 `research-decision/SKILL.md` 结尾。已有同名文件夹时先备份。

### 终端安装命令

| 目标 | macOS 终端、Ubuntu 和其他带 Bash 的 Linux | Windows PowerShell 5.1 或 PowerShell 7 |
| --- | --- | --- |
| Codex | `bash install.sh codex` | `.\install.ps1 codex` |
| Claude Code | `bash install.sh claude` | `.\install.ps1 claude` |
| Antigravity | `bash install.sh antigravity` | `.\install.ps1 antigravity` |
| WorkBuddy 桌面版 | `bash install.sh workbuddy` | `.\install.ps1 workbuddy` |
| 以上四个目录 | `bash install.sh all` | `.\install.ps1 all` |

安装器将技能文件复制到当前用户的目录，无需管理员权限、Python、Node.js 或 Git。安装过程不联网、不改助手配置。`all` 会创建全部四个目录，即使某个助手还没安装。请先安装你要使用的助手。

**Windows 与 WSL 用户**请在运行助手的系统中执行安装命令。Windows 桌面应用通常读取 Windows 用户目录，WSL 里的 Codex 通常读取 Linux 用户目录。两边都用就分别安装。若 PowerShell 的执行策略阻止脚本，请按上面的手动安装方法复制文件。

### 安装位置与调用

`~` 表示当前用户的主目录，在 Windows PowerShell 中可用 `$HOME` 查看。下表给出默认位置。若使用自定义配置目录，按后文指定实际路径。

| 助手与官方说明 | 个人技能目录 | 安装后怎样使用 |
| --- | --- | --- |
| [Codex CLI / IDE](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | 在对话中输入 `$research-decision` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | 在对话中输入 `/research-decision` |
| [Google Antigravity](https://antigravity.google/docs/customization-discovery/) | `~/.gemini/config/skills/` | 请助手使用 `research-decision`，支持[斜杠调用](https://antigravity.google/docs/migration/workflows-to-skills/)的版本也可输入 `/research-decision` |
| [WorkBuddy 桌面版](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/FAQ) | `~/.workbuddy/skills/` | 在技能页确认启用后，在对话中指定技能名。未发现时请用 ZIP 导入 |

执行后新建对话。如未识别，检查是否多套了一层目录，再重启助手或刷新技能列表。Antigravity 还会扫描 Codex 所用的 `~/.agents/skills/`，其专用目录优先。跨平台是指安装器和技能文件可移植，各助手可运行的操作系统、功能及版本以官方说明为准。

其他支持 [Agent Skills](https://agentskills.io/specification) 的助手可以指定其技能父目录，也可用于项目级安装。以下示例将文件复制到指定目录下的 `research-decision/`。请按助手文档替换实际路径。

```bash
bash install.sh --dir "$HOME/my-project/.agents/skills"
```

```powershell
.\install.ps1 -SkillsDir "$HOME\my-project\.agents\skills"
```

## 第一次试用

把下面的文字发给助手，无需在终端输入。

> 请使用 research-decision 判断我的研究方案。33 篇报告包含 34 个独立样本，一篇报告有两批不同的学生。我要统计使用标准化测验的样本比例。我倾向用 33 作分母，你是否同意？什么情况下应改变判断？

如果全部样本都适用，分母为 34。如果改为统计至少报告一个标准化测验的报告比例，分母为 33。评价偏倚风险还需核对工具版本和各条目适用层级。

> 请使用 research-decision 审查审稿人的意见。A 组显著，B 组不显著，能否断言组间有差异？检索支持和反对的证据，给出英文回复。

参见[有检索依据的演示](examples/dispute.md)和[多轮行为测试](tests/scenarios.md)。重大决定可要求助手按[模板](skills/research-decision/assets/decision-record.md)记录初始建议、依据和后续变更。

## 文献检索与隐私

核心判断可独立使用。出现实质性争议时，优先调用同一助手环境中已安装的 [nature-academic-search](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-academic-search) 执行多来源检索。需要该集成时请按照[上游说明](https://github.com/Yuan1z0825/nature-skills)单独安装。此包不捆绑上游代码、密钥或学术服务。

缺少该技能或专用服务时，改用获准的学术索引、网页检索和本地资料。离线时只核对允许使用的材料。实际检索能力取决于助手、网络和授权。要求助手说明检索范围和限制，避免发送未公开的手稿或个人信息。

优先阅读与争点直接相关的领域顶刊及方法学研究。期刊影响因子仅帮助筛选，数值需注明年份及官方来源。结论由研究设计、证据质量及其与当前问题的匹配程度决定。见[争议检索流程](skills/research-decision/references/dispute-search.md)。

## 更新、备份与卸载

取得新版完整仓库后，在新版根目录运行下面的命令。以 Claude Code 为例，可将 `claude` 换为上表其他目标或 `all`。

| 系统 | 备份后更新 |
| --- | --- |
| macOS / Linux | `bash install.sh claude --update` |
| Windows PowerShell | `.\install.ps1 claude -Update` |

普通安装会跳过已识别的同名技能。更新时旧版移至技能目录外的 `.research-decision-backup.*` 文件夹，终端显示完整路径。自定义修改保留在备份中，需要时手动合并。若不可识别或目标是符号链接，先检查路径。卸载时仅移走目标技能目录下的 `research-decision` 文件夹。ZIP 导入的技能可在助手的技能管理页卸载。

## 可选核查工具和开发测试

只有 CSV 核查和开发测试需要 Python 3.9 或以上版本，使用标准库。仓库内的样例数据为虚构数据。核查工具只读取本地 CSV，标记重复记录及潜在依赖，无法自动识别样本重叠或判定研究资格。详见[输入格式与退出码](skills/research-decision/references/synthesis.md)。

```bash
python3 skills/research-decision/scripts/audit_units.py examples/units.csv
python3 -B -m unittest discover -s tests -v
```

Windows 可将 `python3` 换为 `py -3`。安装测试使用临时目录。仓库维护者可在包含 [verify.yml](.github/workflows/verify.yml) 的默认分支上，通过 GitHub **Actions → Verify installers → Run workflow** 手动验证 Ubuntu、macOS、Windows PowerShell 和 PowerShell 7。工作流不自动发布任何文件。

修改 [技能源文件](skills/research-decision/SKILL.md) 后，在仓库根目录执行 `python3 -B tests/build_package.py` 重建独立包，再跑测试。仓库内的 `agents/openai.yaml` 只提供 Codex 界面元数据，核心规则和检索流程均在通用技能目录中。
