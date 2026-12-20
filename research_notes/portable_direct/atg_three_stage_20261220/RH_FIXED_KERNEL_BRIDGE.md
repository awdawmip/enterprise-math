# 固定核 RH 接入：全实域显式余量

2026-12-20。仅限普通素数与完整整数背景形成的原固定核，不是正式 Result 或独立 Review，也未重编整个 Lean 工程。

## 结论

接入外部已独立机器核验的经典 RH，以及下列固定的项目内部作者证明后，原核对每个实数 \(x\ge1\) 满足 \(G(x)>\sqrt{x}/50\)；更精确地，\(x\ge10^{14}\) 时 \(G(x)>0.217\sqrt{x}\)。因此原始精确核的节点不需要未知的起始网格。近似算子、随窗变化的采样指数和新的最优裕量不在本桥覆盖范围。

## 依赖及拼接

1. 外部 [OpenAI family 384](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md) 通过[正式解答定理 `riemannHypothesis`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L23-L25)直接交付 Mathlib 经典 RH（非平凡 ζ 零点的实部为 1/2）。[MIT](https://math.mit.edu/~drew/erh/) 与 [Waterloo](https://www.math.uwaterloo.ca/~mrubinst/openai_erh/) 独立机器核验。这里采用普通 RH，不把 BSD 或全部 ATG 依赖迁入项目。
2. 项目 [R11 §§1–4](https://github.com/awdawmip/enterprise-math/blob/26e4da82/research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/PRIME_SQUARE_BIAS_AND_SIGN_CRITERION.md) 指定 \(G=T-K+Q\)，\(|K|\le2\)，以及 RH 下规格化的非平凡零点项绝对值不超过 \(C_T=\sqrt2(3\log3-\gamma_E-\log(4\pi))\)。在 \(T=3q^*(2x)-q^*(4x)-2q^*(x)\) 中，平凡零点尾的第 \(j\) 项相对于 \(x^{-2j}/[2j(2j+1)]\) 的系数是 \(2-3\cdot4^{-j}+16^{-j}=(1-4^{-j})(2-4^{-j})>0\)，故 \(T\ge-C_T\sqrt x\)。
3. [Dusart, Theorem 5.2](https://arxiv.org/pdf/1002.0442#page=4) 给出所有 \(t>3594641\) 的 \(|\vartheta(t)-t|<0.2t/\log^2 t\)。当 \(x\ge10^{14}\)，整个平方窗口 \([\sqrt x,2\sqrt x]\) 有 \(t\ge10^7\) 和 \(\log t>16\)。由 [R14 式 (5)](https://github.com/awdawmip/enterprise-math/blob/2b89546c97c254d3843db06686178a82276782e9/research_notes/portable_direct/rh_density_tail_arbitrary_power_sampling_20261201_e7559a/REPORT.md)，有 \(Q\ge Q_2\ge(c_{\rm sq}-2\sqrt2/1280)\sqrt x\)。其中 \(c_{\rm sq}=6\sqrt2-8\)。
4. 拼接得到 \(G(x)/\sqrt x\ge c_{\rm sq}-C_T-2\sqrt2/1280-2/10^7>0.217\)；最后一步以既有严格下界 \(c_{\rm sq}-C_T>0.2199\) 及 \(2\sqrt2<3\) 用有理数复算。R14 的已存作者证书覆盖全部实 \(1\le x\le10^{29}\)，下界为 \(1/50\)，与新高段重叠；因此没有漏掉连续区间或端点。

本轮做了定义、尾项符号、量词及有理余量的复核。外部 Lean 核验属于对应验证者；内部 R11/R14 输入仍依其作者证据，本轮未另跑其完整证书或在 Lean 中证明整条桥。
