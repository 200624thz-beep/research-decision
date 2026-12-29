# 争议复核示例

## 审稿意见与判断

假设审稿人认为，A 组的效应显著而 B 组未达显著，因此作者应在摘要中声称 A 组效应更强。

**建议保留两组的估计值和区间，暂不声称存在组间差异。** 两个组内检验分别问各组效应是否为零。组间问题要估计两组效应之差，并评估这个差值的不确定性。

举一个可复算的虚拟例子。两个独立、近似正态的效应估计分别为 0.20 和 0.19，标准误都为 0.10。双侧检验的 z 值是 2.0 和 1.9，分处常用的 1.96 临界值两边。差值为 0.01，标准误约为 0.141，95% 置信区间约为 [−0.267, 0.287]。两组完全可能有相近的真实效应。

## 检索到的观点如何影响判断

| 文献和核查位置 | 能支持什么 | 应用边界 |
| --- | --- | --- |
| [Nieuwenhuis、Forstmann 与 Wagenmakers，2011，Nature Neuroscience](https://www.nature.com/articles/nn.2886)，摘要 | 论文调查了神经科学研究中误用两次检验判断交互的问题，支持直接比较效应 | 统计推理适用。该领域的错误发生率不能直接推到教育研究 |
| [Altman 与 Bland，2003，The BMJ](https://www.bmj.com/content/326/7382/219)，独立性条件、骨折示例及结尾 | 给出直接比较两个独立估计的思路，并提醒交互检验可能效能有限 | 同一批受试者的两项相关系数有依赖，不能照搬独立估计公式 |
| [CONSORT 2025 解释文件，The BMJ](https://www.bmj.com/content/389/bmj-2024-081124.full.print)，亚组分析及交互报告段落 | 建议报告组间效应差及区间，避免仅凭显著性作判断 | 适用于随机试验。其他设计可以借鉴统计逻辑，不能宣称受其强制约束 |

**最有力的异议**是交互检验可能效能不足。这意味着不能因差异检验未达显著就声称两组等效。本次检索未找到支持仅凭两个显著性标签判断差异的直接依据。若作者实际要问每组内关联有多大，可单独报告各组结果。若后续提供了适当的直接比较，依据差值、区间和研究设计重新判断。

## 可用的审稿回复

> We agree that the subgroup estimates merit attention. The two within-group tests address whether each effect differs from zero. A claim that the effects differ between groups requires a direct comparison that accounts for any dependence between the estimates. We will report the subgroup estimates and confidence intervals and limit our interpretation to what those analyses support.

## 本次核查范围

2026-12-29，按 nature-academic-search 多来源检索流程操作。专用 MCP 不可用，备用脚本未能联网。实际核对范围为公开网页检索返回的出版方摘要、正文摘录和期刊指标摘录。没有完成全文系统检索或逐篇撤稿核验。示例数据由作者构造。

- 主要检索词包括 `"Erroneous analyses" site:nature.com/articles/nn.2886 two comparisons significance`、`site:bmj.com "Interaction revisited" 219 Bland independent estimates differences significance`。
- 反向查找适用边界使用 `"subgroup analysis" "low power" "within subgroup" interaction estimates exceptions inference BMJ`。
- [Nature Neuroscience 官方指标页](https://www.nature.com/neuro/journal-impact)在本次核查时列出 2025 年 JIF 为 20.3。该数字只说明检索时的期刊指标，与 2011 年论文的论证强度分开判断。网页会滚动更新。
