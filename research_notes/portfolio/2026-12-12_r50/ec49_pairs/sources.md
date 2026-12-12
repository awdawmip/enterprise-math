# 依据和有限复算

## 项目内依据

沿用[题书](../../../../research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md)和[刊发记录](../../../../research_task_records/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122/TP2-DB171770183E82051548.json)中的真实锚及素数分母问题。BRC16943、EC49FWS 的冻结材料、单位分母类、相位和此前固定标签的出处见[先行稿来源表](../ec49/sources.md)。[该稿第 2、4 节](../ec49/README.md)已给 $\delta$ 的范围、单枚素数的逆元表示、逐素数误差和不计掩码的同锚两素数上界。本文保留两个掩码，精算重合与局部二阶矩，进而求覆盖比例的第二项。

除下列 Kloosterman 分数和外，解析依赖还有[小模数短窗估计](../ec49_short/README.md)及其[外部依据](../ec49_short/sources.md)。这里只有至多固定对数幂的模数，允许按外窗半宽 $\ell$ 计每个子段的误差。常数允许无效。局部一次矩另用 [André Weil 的素模 Kloosterman 界](https://doi.org/10.1073/pnas.34.5.204)，同先行稿式 (14) 的输入。这里未复证该经典定理。

## 双线性输入

两式均用 $e(t)=\exp(2\pi i t)$、$\bar m$ 为模 $n$ 逆元，求和只取 $(m,n)=1$。所引两份 PDF 均核对定理页与本稿的适用范围，未独立审查各自的证明。

1. Alexandru Pascadi，[Sums of Kloosterman fractions and applications](https://arxiv.org/pdf/2611.34917v1)，2026-11-25 的预印本 v1，第 2 页定理 1.1。所读 PDF 的 SHA256 为 `70c3a6d3f6d15cf5decd1b2c45af426e6ed93c88e69844c2c360d599094e85b8`。对任意复系数和 $0<|a|\ll N^{4/3}$ 的整数 $a$，有
$$
 \left|\sum_{m,n\le N}^{(m,n)=1}\alpha_m\beta_n
             e(a\bar m/n)\right|
 \ll \|\alpha\|_2\|\beta\|_2 N^{11/12+o(1)}.
$$
[联合计数式 (12)](pairs.md)取 $a=-jk$，仅长到固定对数幂。大段零系数允许，素数和等差数列都放入系数。
2. Sandro Bettin、Vorrapan Chandee，[Trilinear forms with Kloosterman fractions](https://arxiv.org/pdf/1502.00769v1)，2015-02-03 的 v1，第 2 页定理 1 式 (1.2)。所读 PDF 的 SHA256 为 `439665281e775e8369e222c959f2cad0221aa57dc7d1338efdae1c99029d7f20`。用同一双线性和时，把该文第三个变量只取 $1$，$\vartheta=-jk$。$m,n$ 各拆成有界多个 $M/2\le m\le M,\ N/2\le n\le N$ 的段，$M,N\asymp_H x$。相对于系数二范数乘积，定理给出的两项为
$$
    O_{\theta,H}\big(x^{7/10+1/4+\theta}
                   +x^{3/4+1/8+\theta}\big)
       \ll_{\theta,H} x^{19/20+\theta},\qquad \theta>0 .
$$
其中 $(1+|\vartheta|/(MN))^{1/2}$ 有界。取 $\theta<\epsilon$，即可在正文所列较长窗口中使用这条输入。

## 有限核对

在本目录用 Python 3.10 或更新版本运行

```sh
python3 -BI -S verify.py | cmp - checked.json
```

[程序](verify.py)仅用标准库，[输出](checked.json)含程序 SHA256。有限核对包括以下内容。

- 从原斜率列表直接判定 $C_{11}$，遍历模 110 的 484000 个 $(u,v,h)$，逐一对照 8640 条非空局部纤维的整轨道。另对 $1\le k\le110$ 穷举相容的 137360 个有序单位对，直接计算交集。两种平均都是 $2929/6050$。对 $2\le b\le110$ 的 3715 个真实锚按 $p=p_0+tb$ 直接核对 $408650$ 个模 $110b$ 的候选值，含锚 $1/2$ 的 $54/80$。
- 对六个有限窗口，一次按 $(p,b)$ 由原判据逐锚计数，另一次按 $(p,q,k)$ 用式 (10) 枚举。合计测试 487437 个候选三元组。两法按 $(a\bmod110,b)$ 分组的同锚对数完全一致，合计 130841 对，其中一窗无碰撞。窗口只作算术测试，不要求满足渐近定理的幂次下限。
- 用有理区间计算[主文式 (1)](README.md)的系数。全部素数的积为 $\zeta(2)\zeta(3)/\zeta(6)$，可由 Euler 因子相乘直接验证。去掉 $2,5,11$ 后用标准偶次值、Machin 公式、$\log 2=2\operatorname{atanh}(1/3)$ 及 $\zeta(3)$ 前五万项和积分夹尾。所得
$$
 1.1963156849<c_1<1.1963156850,\qquad
 0.9000609755<c_2<0.9000609756,\qquad
 0.7155856090<c_1^2/2<0.7155856091 .
$$
另有 97550 个整数与有理数代入检查临界区不等式。上述有限计算没有验证无穷参数上的误差或外部输入。
