# 真实有限 Gram 对象上的完整二次修正多轮检验

Status: `INDEPENDENT PORTABLE RESEARCH NOTE / AUTHOR CHECK / NOT AN INDEPENDENT REVIEW / NO FORMAL TASK, CLAIM, RESULT OR REVIEW`

Date: `2026-12-08` (Asia/Taipei)

对应任务：`RS-RST-EXACT-QUADRATIC-REPAIR-20261204` 的完整二次修正部分。同任务的余核/合法逆已由 `research_notes/portable_direct/rst_r17_cokernel_reproduction_20261208/` 独立给出并复核；本笔记只处理其明确留下的“真实对象上多轮、非零交叉项、累计位移”检验，不与余核笔记重复。

## 1. 冻结输入

| 文件 | 路径 | LF 规范化 SHA-256 |
|---|---|---|
| R16 格脚本 | `rh_lattice_fifth_diagonal_gaussian_limits_20261203_e7559a/arithmetic/sieve_lattice.py` | `699149c1318d8d57167f11aa3646ca423f1f657b75eb190de7b960f38f706cb0` |
| R15 除数脚本 | `rh_divisor_gram_critical_height_20261201_e7559a/arithmetic/certify_divisor_projection.py` | `afe93077f54029db467e6d51f3309eeecc974503bfdb6fba023c1f710b0f3202` |
| 合数块算术 | `rh_composite_blocks_power_windows_two_box_20261203_e7559a/arithmetic/composite_blocks.py` | 见 `verification_output.json` |

按 git blob 字节（LF）比对哈希，不受 Windows CRLF checkout 影响。全部运算为 `fractions.Fraction`。

## 2. 真实二次对象

取冻结 R17 设置 \(X=16,R=3,W=2\)。由冻结权 \(\lambda_d\) 得源
\(b(n)=\mathbf 1_{(n,W)>1}\sum_{d\mid n}\lambda_d\)，真实向量

\[
v_n(x)=\frac{b(n)\,\Omega_x(n)}{x},\qquad x=X,\dots,2X,\quad n\in\{X+1,\dots,8X-1\},\ (n,W)>1.
\]

实测有 55 个活跃向量、17 个闭整数节点，Gram \(G_{mn}=\sum_x v_m(x)v_n(x)\) 为 55×55 精确有理矩阵，其中 1357 个非对角元非零。取首个非零对 \((n_0,n_1)=(18,20)\)，
\(G_{18,20}=-77/332928\neq0\)，因此固定基点 \(v_0=e_{18}\) 沿方向 \(e_{20}\) 的交叉项 \(B(v_0,e_{20})=2G_{18,20}\neq0\)，合法右逆

\[
L(r)=\frac{r}{2G_{18,20}}.
\]

目标取自真实对象本身：\(\tau=Q(e_{18}+\tfrac14e_{20})\)，其中 \(Q(c)=\|c^\top V\|^2\)。残差约定 \(r=\tau-Q(v)\)。

## 3. 完整更新式与四轮结果

记 \(w=v-v_0=s\,e_{20}\) 为累计位移，\(h=L(r)\)。交叉项 \(B(u,w)=2u^\top G w\)，平方项 \(Q(h)=h^\top G h\)。由 \(B(v_0,Lr)=r\)，完整恒等式（方法报告 §5）为

\[
r_{\rm new}=\tau-Q(v+h)=-B(w,h)-Q(h).
\]

四轮精确结果（完整分数见 `verification_output.json`）：

| 轮 | 交叉项非零 | 更新式残差 == 直接重算残差 | 累计位移 \(s\)（末值节选） |
|---:|:---:|:---:|---|
| 1 | 否（\(w=0\)） | 是 | \(85364039/400276800\) |
| 2 | **是** | 是 | \(961979026952852300621881/400830974769349\) |
| 3 | **是** | 是 | \(9932729386064461271349996944652549315690\dots\) |
| 4 | **是** | 是 | \(1007027574188755186900540536598599922269\dots\) |

第 2–4 轮每一步都由“更新式算出的缺陷”和“从当前完整对象重新代回 \(Q\) 算出的缺陷”精确相等。这满足任务书的验收点：真实项目对象、多轮、完整交叉项非零时的逐轮核对，并保留累计位移 \(s\)。

## 4. 边界

- 这只是有限四轮恒等式检验，**不声称**收敛、无限推进或有效域定理；累计位移 \(s\) 逐轮更新并被记录，但没有证明有界。
- 目标 \(\tau\) 取自同一真实 Gram 对象（\(s^\*=1/4\)），没有用任意数字替代原算术源；原权 \(\lambda\)、\(b(n)\)、\(\Omega_x\) 与端点均来自冻结源。
- 固定基点右逆 \(L(r)=r/(2G_{18,20})\) 与“当前导数逆”是不同算法；本笔记没有混用。
- 余核完备性、受限逆和完整成本比较见同任务的 `rst_r17_cokernel_reproduction_20261208`，本笔记不重复。

## 5. 复现

```bash
cd research_notes/portable_direct/rst_real_quadratic_rounds_20261208_independent
python -B verify.py
```

只用标准库，8 项断言全部 PASS，写出 `verification_output.json`。中间源副本写在 `.work/`，已由 `.gitignore` 排除。

## 6. 归属

冻结源与任务书归原作者；本轮贡献是上述真实 Gram 上的四轮完整交叉项检验与复算脚本。作者自检，不是独立 Review、foundation 或 working truth。
