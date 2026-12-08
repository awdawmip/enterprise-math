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

附录 A 给出精确二阶矩
\[
N_2=\int_1^4\Omega_1(u)(\log u)^2du=\frac{26}{3}s^3-10s^2+4s,
\]
并检验中心密度的一阶模型。模型预测 \(S(x)=-0.0902245\ldots\,x/L^2=-J(N_2-2A_0M_1)x/L^2\)；\(x=10^6,\ldots,10^{10}\) 的实测为
\(-0.0233,-0.0378,-0.0389,-0.0493,-0.0526\)，即预测的 \(0.26\)–\(0.58\)。五尺度的比值可用经验模型 \(1-C/L\)（\(C\approx9.6\)–\(10.3\)）描述。\(1/L\) 外推截距 \(-0.0953\pm0.0070\) 与候选相差 \(0.7\sigma\)，自由极限斜率 \(b_\infty=1.115\pm0.059\) 与 \(1\) 相差约 \(2\sigma\)。该系数现在是与数据相容的极限候选，仍不登记为定理。

附录 B 给出：在中心 \(X=x\) 处自适应截断与固定窗口重合，故
\(P(x)=-sx+O(x/L)\)。因此 \(P+A\) 的联合能量由 \(\frac34s^2X\) 支配，自适应截断只改善三因子块的能量，不能整体改善联合余量。

附录 C 把中心域按 \(v=\log u\) 分成 32 箱，直接测出密度亏损系数 \(c(u)\)：在 \(10^{10}\) 它从约 \(4.03\) 升到 \(4.81\)。同一个分箱 \(c(u)\) 在五个尺度上复现 \(S\) 到 \(0.5\%\) 以内。五尺度的分箱斜率可用 \(1-10/L\) 近似。\(-0.0902\) 是该模型对应的候选极限。单尺度的同阈值素数/随机对照未显示小素数边界层模型在受测阈值下的预期趋势。

## 文件

| 文件 | 内容 |
|---|---|
| `REPORT.md` | 完整推导、边界、开放对象 |
| `verify.py` | 只用标准库的复算脚本 |
| `verification_output.json` | 脚本输出（运行后生成） |
| `AUTHOR_CHECKS.md` | 作者逐条核对与限制 |
| `REPLAY_RESULT.json` | 实际运行记录与文件摘要 |
| `REPLAY_DEPENDENCIES.json` | 父节点冻结输入的 sha256 |
| `finite_scan_1000000000.json` | 可选第四尺度扫描输出 |
| `bin_deficit.py` | 附录 C 的分箱密度亏损脚本 |
| `bin_deficit_1e6_b32.json` … `bin_deficit_1e10_b32.json` | 五个尺度的 32 箱扫描输出 |
| `fit_five.py` / `fit_joint.py` / `fit_binf.py` | 五尺度 \(S\) 回归、联合分箱拟合、自由极限斜率拟合 |
| `boundary_scan.py` / `boundary_random.py` | 边界层连续模型与同阈值素数/随机对照 |
| `boundary_1e8_b16.json` / `boundary_random_1e8.json` | 边界层对照输出 |

## 复现

```bash
cd research_notes/portable_direct/rh_x_dependent_cutoff_profile_cancellation_20261208
python -B verify.py
python -B verify.py --scan 1000000000   # optional fourth scale, ~4 min
python -B bin_deficit.py 10000000000 --nbins 32 --out bin_deficit_1e10_b32.json  # high scale
python -B fit_five.py; python -B fit_joint.py; python -B fit_binf.py  # five-scale regression
```

脚本不联网、不查询零点、不运行父节点生成器；它只用筛法给出 \(c_S\) 的区间，并用 `Fraction`/`Decimal` 核对 \(\mathbb Q[s]\)-恒等式和数值常数。可选扫描写出 `finite_scan_1000000000.json`。默认 `verify.py` 从脚本所在目录读取附录 C 的五个分箱 JSON，并在当前目录写入 `verification_output.json`。`bin_deficit.py` 用于重新生成分箱。

`REPLAY_RESULT.json` 的文件长度和 SHA-256 按 Git blob 原始字节核对。工作副本若转换了行尾，可通过 `git show <commit>:<path>` 读取 Git 原件。

## 关键限制

1. 本轮把父节点的绝对误差 (2.5)/(3.3) 当作冻结输入，并额外检查它对窗口中心一致。这个一致性是父节点证明结构的直接延伸，但本轮没有重写父节点的全部算术证明。
2. 本轮没有重算素数组的完整证明；附录 B 直接引用父节点 `shifted` (2.7) 得到 \(P(x)=-sx+O(x/L)\)，并由此说明联合能量不改善。混合块的下一阶没有计算。
3. 能量上界 \(O(X(\log\log X)^6/L^4)\) 来自父节点的绝对误差，不是最优阶；真实第二项仍开放。附录 A 的 \(-0.0902x/L^2\) 是数据支持的极限候选，不是定理：五个有限尺度的比值为 \(0.26\)–\(0.58\)，可用 \(1-C/L\) 拟合；\(1/L\) 外推截距 \(-0.0953\pm0.0070\)，自由极限斜率 \(b_\infty=1.115\pm0.059\)。附录 C 的 \(c(u)\) 是 \(10^6\)–\(10^{10}\) 的分箱测量；斜率缺口 \(1-10/L\) 中的 \(10\) 没有解析来源，二次拟合会使它移动约 \(\pm2\)。
4. 本笔记是作者检查，不是独立 Review，也不构成 foundation 或 working truth。
