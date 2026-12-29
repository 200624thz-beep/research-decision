# Research Decision · 科研决策与独立判断

供 Codex 使用的科研决策 Skill，适用于研究设计、统计方法、系统综述、Meta 分析、结果解释、引文核查与审稿争议。支持中文和英文提问。版本 1.0.0。

它要求助手先确定研究目标和比较标准，再给建议。用户反复追问时，助手应说明哪些事实仍然成立。发现自己误读了数据或漏掉了反证时，应明确纠错，列出需要同步修改的分析和文本。

## 在 Ubuntu 上使用

解压 GitHub 仓库压缩包，进入含本文件的目录。在终端执行下列命令安装到个人 [Codex 技能目录](https://developers.openai.com/codex/skills/)。若已有同名目录或链接，命令会停止并保留原版本。

```bash
dest="$HOME/.agents/skills/research-decision"
mkdir -p "$HOME/.agents/skills" &&
  mkdir "$dest" &&
  cp -R skills/research-decision/. "$dest/"
```

也可以仅在某个项目中使用。把上面两处 `$HOME` 改为项目根目录的绝对路径。单独分发的安装包解压后已经包含 `research-decision/`，复制该目录到技能目录即可。重新打开 Codex 会话后输入 `$research-decision` 显式调用。自动触发取决于宿主和上下文。

### 启用争议文献检索

完整复核流程需要同一环境中的 [nature-academic-search](https://github.com/Yuan1z0825/nature-skills/blob/main/skills/nature-academic-search/SKILL.md)。已安装时可以直接联用。否则按[上游项目](https://github.com/Yuan1z0825/nature-skills)说明安装该技能及所需服务。本仓库不复制上游代码，不含密钥，安装时不会联网。

当用户、合作者或审稿人反驳科学判断，或助手要反驳某个研究结论时，技能要求先启动多来源检索。优先寻找高影响因子领域顶刊及与研究设计贴合的方法学论文，分别检索支持和反对意见。引用时交代论文实际发现、具体位置、适用范围以及对当前判断的影响。JIF 只用于选刊，数值需附年份和官方来源。

专用服务不可用时，使用获准的备用检索渠道并标明实际覆盖范围。用户要求离线时仅依据获准材料回答。技能通过指令引导模型，无法保证模型每次都调用工具。可根据真实工具调用记录和引用原文复核。

## 直接试用

```text
$research-decision 我认为应该按论文计算比例。33 篇报告包含 34 个独立样本，
我要描述的是使用标准化测验的样本占比。请给出建议和会改变结论的条件。
```

如果 34 个样本都适用，分母为 34。若问题改成“至少报告一种标准化测验的报告占比”，分母为 33。偏倚评价单位还要核对工具版本与评价条目。不能从这两个分母直接推出统一规定。

```text
$research-decision 审稿人说一组显著、另一组不显著就能证明调节成立。
请检索相关顶刊论文，检查我的判断，给出可以用于审稿回复的英文措辞。
```

见[带检索依据的完整示例](examples/dispute.md)。示例使用虚拟数据，不包含真实研究手稿。检索规则见[争议复核流程](skills/research-decision/references/dispute-search.md)。

## 项目内持续使用

如希望项目内的科研争议默认进入复核流程，可把以下内容放入该项目的 AGENTS.md。使用前先安装两项技能。

> 在研究设计、分析选择、结果解释和审稿争议中使用 $research-decision。遇到实质反驳时主动联用 $nature-academic-search，检索相关高影响因子顶刊和方法学论文的支持与反对证据。注明证据位置和适用限制。事实或目标改变时解释改判理由。检索受限时如实披露。

重要决策可要求助手使用[决策记录模板](skills/research-decision/assets/decision-record.md)追加变更记录。跨会话使用时需提供可读的既有记录。对外检索请使用公开术语，避免发送机密材料。

## 可选的本地核查与测试

Python 3.9 及以上，仅需标准库。在仓库根目录运行以下命令。

```bash
python3 skills/research-decision/scripts/audit_units.py examples/units.csv
python3 -B -m unittest discover -s tests -v
```

示例为合成数据，预期得到 33 份报告、33 项研究和 34 个样本。工具只读 CSV，提示重复行、同一结果重复报告、来源冲突和同一合并内同一队列的多条结果。它无法确认样本独立性或判定是否该删除记录。参考[输入约定和退出码](skills/research-decision/references/synthesis.md)。

自动化测试覆盖脚本。科研建议的稳定性、主动纠错和文献检索另用[对话场景](tests/scenarios.md)复核。代码通过测试并不证明研究结论正确。

## 仓库内容

- [主规则](skills/research-decision/SKILL.md)及 Codex 界面配置位于 `skills/research-decision/`。
- [证据与引文](skills/research-decision/references/evidence.md)、[研究方法](skills/research-decision/references/methods.md)和综述核查指南按任务加载。
- `examples/` 为公开示例，`tests/` 为回归测试与对话场景。安装技能时只需复制 `skills/research-decision/`。
