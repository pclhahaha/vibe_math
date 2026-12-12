# 公式审计报告（2026-12-12）

生成命令：`python scripts/audit_formulas.py`（原始数据见同名 `.tsv`）。

- 公式总数 **2203**（与 KaTeX 解析检查同源）
- 语义：verified **1** · consistent **1** · suspect **0** · mismatch **0** · skipped 2201（符号运算/矩阵/集合等不做数值化）
- 结构问题 **0** 条
- 排版提示 **946** 条（`\text{中文}` 等，实测渲染正常，仅字体回退）
- 正文未转义 `<` **0** 处，分布在 **0** 个文件

## 〇、覆盖率（为什么大部分公式不做数值化）

| 跳过原因 | 条数 | 含义 |
|---|---|---|
| no-single-relation | 1104 | 没有唯一的关系符（纯表达式或链式等号） |
| unsupported-tex | 1079 | 含求和/积分/矩阵/分段等符号结构 |
| complex-unit | 5 | 含虚数单位 i |
| definition-or-constraint | 4 | 两侧变量无交集，是定义式或约束式 |
| function-definition | 4 | 左侧是函数定义 T(x)=… |
| differential | 2 | 微分记号（ds、dt），不是可独立取值的变量 |
| matrix-transpose | 2 | 含转置/行列式/迹 |
| singular-domain | 1 | 随机抽样点落在定义域外 |

### 全部可数值检验的公式

| 文件 | 结果 | 细节 | 公式 |
|---|---|---|---|
| content/epsilon-delta.html | consistent | 24 个样本一致 | `|x^3-1|=|x-1|\cdot|x^2+x+1|` |
| content/riemann-lean.html | verified | 44.1176 \approx 44.1 | `\frac{2.5\times10^{5}\times 3\times10^{3}}{1.7\times10^{7}}\approx 44.1` |

覆盖率 2/2203 ≈ 0.09%。

### 结论

1. 语法层：2203 条公式全部可被 KaTeX 解析（另有 `check_katex.mjs` 强制 0 失败）。
2. 数值层：只有 2 条能化成语义等价的可计算表达式，其余是符号陈述（求和、积分、矩阵、链式等号、定义式），CAS 无法判定对错。
3. 因此“公式正确性”不能靠数值抽查兜底：要么形式化（Lean），要么人工/LLM 逐条审阅陈述语义。
4. HTML 层：正文里未转义的 `<` 已全部转义（`--fix-html`），浏览器不会再把它当标签开头。
5. `\text{中文}` 共 946 条：实测浏览器字体回退可正常显示，仅 KaTeX 会报字体度量警告，保留。


## 一、语义不符 / 存疑

（无）

## 二、结构问题

（无）

## 三、正文未转义 `<`（按文件）

