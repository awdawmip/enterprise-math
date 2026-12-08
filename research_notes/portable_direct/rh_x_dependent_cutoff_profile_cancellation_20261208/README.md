# 依赖 \(x\) 的自适应截断：中心轮廓消去与能量上界

Status: `INDEPENDENT PORTABLE RESEARCH NOTE / PROOF IN THE DECLARED MODEL / NOT INDEPENDENTLY REVIEWED / NOT FOUNDATION / NOT WORKING TRUTH`

Date: `2026-12-08` (Asia/Taipei)

Input snapshot: `12c62df3f960d71d716e2dd008f8c18075af845b`

这是一篇独立的可复现研究笔记，不登记 Task、CLAIM、Result 或 Review，也不改变父节点的冻结级别。父节点：

`research_notes/portable_direct/rh_complete_factor_layers_generating_critical_half_20261208_e7559a/`

## 结论

父节点在固定窗口截断 \(R_\xi=\lfloor e^\xi\sqrt X\rfloor\) 下证明完整三因子能量有正下界

\[
E_\chi(A_{3,\xi})=\frac{\pi^4s^2}{36}\{V_\chi+3(\xi-\xi_*)^2\}\frac X{L^2}+o(X/L^2),
\qquad
M_*=\frac{\pi^4s^2}{36}V_\chi>0.
\]

本笔记检查同一窗内随观察点 \(x\) 变化的截断

\[
R(x)=\lfloor e^{\xi_0}\sqrt x\rfloor,
\qquad
\xi_0=\frac54s-\frac12-c_S.
\]

结论是：在父节点的局部反演与绝对误差对中心一致的条件下，这个自适应截断把完整三因子的逐点主轮廓精确消掉，

\[
A(x)=O\!\left(\frac{x(\log\log x)^3}{(\log x)^2}\right),
\qquad
E_\chi(A)=O\!\left(X\frac{(\log\log X)^6}{L^4}\right)=o(X/L^2).
\]

而同一个 \(\xi_0\) 在固定窗口族中的能量首项是

\[
E_\chi(A_{3,\xi_0})=\frac{\pi^4s^2}{36}M_2\frac X{L^2}+o(X/L^2),
\qquad
M_2=V_\chi+3(\xi_0-\xi_*)^2>0.
\]

因此 \(M_*X/L^2\) 不是所有 \(x\)-依赖截断的下界；它只是固定窗口族的精确下界。这与父节点的固定族定理不矛盾：父节点的 \(\xi(X)\) 在一个窗内是一个常数，本笔记的 \(R(x)\) 在窗内随 \(x\) 改变。

## 文件

| 文件 | 内容 |
|---|---|
| `REPORT.md` | 完整推导、边界、开放对象 |
| `verify.py` | 只用标准库的复算脚本 |
| `verification_output.json` | 脚本输出（运行后生成） |
| `AUTHOR_CHECKS.md` | 作者逐条核对与限制 |
| `REPLAY_RESULT.json` | 实际运行记录与文件摘要 |
| `REPLAY_DEPENDENCIES.json` | 父节点冻结输入的 sha256 |

## 复现

```bash
cd research_notes/portable_direct/rh_x_dependent_cutoff_profile_cancellation_20261208
python -B verify.py
```

脚本不联网、不查询零点、不运行父节点生成器；它只用筛法给出 \(c_S\) 的区间，并用 `Fraction`/`Decimal` 核对 \(\mathbb Q[s]\)-恒等式和数值常数。

## 关键限制

1. 本轮把父节点的绝对误差 (2.5)/(3.3) 当作冻结输入，并额外检查它对窗口中心一致。这个一致性是父节点证明结构的直接延伸，但本轮没有重写父节点的全部算术证明。
2. 本轮只计算三因子能量 \(E_\chi(A)\)，没有计算自适应族的普通素数组 \(P(x)\) 或混合块 \(2\langle P,A\rangle\)。
3. 能量上界 \(O(X(\log\log X)^6/L^4)\) 来自父节点的绝对误差，不是最优阶；真实第二项仍开放。
4. 本笔记是作者检查，不是独立 Review，也不构成 foundation 或 working truth。
