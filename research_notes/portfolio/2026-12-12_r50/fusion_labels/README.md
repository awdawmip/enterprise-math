# 素数融合　四个有向相位里，哪两个真来自同一对系数

母题 `OBJ-PRIME-FUSION-MACHINE-CHECKED-THEOREM-PACKAGE`，2026-12-13，知情 Driver `EM-DVR-3EFD0A` 的 PORTABLE 作者研究。本文为外部整数代数证明和有限精确复算，未做 Lean 形式化、独立审查或正式准入。

**结论。** 对同一组正整数本原系数产生的高斯、艾森斯坦两个带标号通道，设原系数指定的相位（pointed phase）为 $r=-a/b\bmod H$。给定一个融合多项式根，从它读出的有向通道即使能恢复出合法的无序系数对，**这个根自身仍可能是别的局部符号拼合**。在给定的合法通道下，实际来自原系数的只有互逆的两个指定相位。计算一个居中剩余类并比较整数平方就能精确判断。它们在以下幅度排序中必为第一对或第二对，而且降到第二的所有例外由一条秩一椭圆曲线完整给出。

| $H$ | $(N,C)$ | 全部融合根 | 此通道的有向根 | 真正的指定相位 | 它们的幅度名次 |
|---:|---|---:|---|---|---:|
| 91 | $(13,7)$ | 8 | $18,44,60,86$ | $44,60$ | 1 |
| 221 | $(17,13)$ | 8 | $55,81,191,217$ | $55,217$ | 2 |

第二行是首个反例。若按“取幅度最小的一对”作近似选择，在 $H\le X$ 的全部合法无序正本原系数对中，出错次数为
$$
 B(X)=c_*\sqrt{\log X}+O(1),\qquad
 0.430076082\le c_*\le0.430076133.
$$
允许两个通道为合数。不能据此断言有无限多个双素数通道反例。

[全部例外、生成元和计数常数](elliptic.md) · [全部根的两项计数与典型相位数联合律](population.md) · [精确复算程序](verify.py) · [结果](results.json)

## 1　与 F1、F2 和已有结果的关系

固定公开输入 [298b0cdb](https://github.com/awdawmip/enterprise-math/tree/298b0cdb0de68796350d5240dcf5bed38d6810cd)。沿用[十五条定理刊本](https://github.com/awdawmip/enterprise-math/blob/298b0cdb0de68796350d5240dcf5bed38d6810cd/research/PRIME_FUSION_PUBLICATION_PACKAGE_20260825.md) T1、T2、T4–T7、T10、T11 及 F1 中的 [Channels](https://github.com/awdawmip/enterprise-math/blob/298b0cdb0de68796350d5240dcf5bed38d6810cd/EnterpriseMath/PrimeFusion/Channels.lean)、[PointedRecovery](https://github.com/awdawmip/enterprise-math/blob/298b0cdb0de68796350d5240dcf5bed38d6810cd/EnterpriseMath/PrimeFusion/PointedRecovery.lean)、[MixedLocus](https://github.com/awdawmip/enterprise-math/blob/298b0cdb0de68796350d5240dcf5bed38d6810cd/EnterpriseMath/PrimeFusion/MixedLocus.lean) 的原标号。以下三问有不同的量词。

1. T7 从 $(H,e)$ 判定和恢复无序正本原系数对。这里直接沿用这一判别。
2. T10 在双素数且 $p,q>3$ 的条件下给出有向混合根的四相位轨道，刊本保留 $H=91$ 的四根与八根之别。本文完整保留这个四相位集合。
3. 本文再问，当手中已经有一个具体根 $r$，且第一问的系数对确实存在时，$r$ 是否为该对某种顺序下的**指定线性同余式**的解。在 T10 的四相位 $\{r_0,r_0^5,r_0^7,r_0^{11}\}$ 中，这个附加条件选中 $r_0,r_0^{11}$，其中 $r_0$ 是指定相位。

[既有接口稿](../../../portable_direct/PRIME_FUSION_F2_ONHOUR_INTERFACE_COMPATIBILITY_20261202_c2941c0a.md)和[有公因子时的残差稿](../../../driver/2026-12-03_prime_fusion_residual_operation_filtration_bdf70c9f.md)保留原适用范围。本稿全程要求本原，未放宽 T7、T8 的适用条件。[原 F2 集成任务](../../../../research_tasks/DRIVER_PRIME_FUSION_F2_REVISION_REVIEW_INTEGRATION_20260909.md) `TP2-8A353708D7CBCCD388B8` 以及 EM-PFF2-711F6F 的原冻结结果 `RR-80665B86477BADFB81AD` 有独立的建构、审查和集成路线。本文不提出其附加验收前提，不作 F2 处置，不发起 F3。没有把经典整数载体视为原生 X6 平面，也未推出分解加速、双素数无穷性或外部首创性。

## 2　三个集合和一个精确判别式

设 $a>b>0,\ (a,b)=1$，考察两种输入顺序。定义
$$
 N=a^2+b^2,\qquad C=a^2-ab+b^2,\qquad H=NC,\qquad P=N-C=ab,\qquad \Delta=a^2-b^2.
$$
这里专取非对角正系数。若另计对角，本原时只有 $(1,1)$，给出 $N=2,C=1,H=2$ 和唯一根 $1$，不使用成对排序。

令 $f(X)=X^2+1,\ g(X)=X^2+X+1$。比较以下三层
$$
 \begin{aligned}
 \mathcal R_H&=\{r\bmod H:f(r)g(r)\equiv0\bmod H\},\\
 \mathcal M_{N,C}&=\{r\bmod H:f(r)\equiv0\bmod N,\ g(r)\equiv0\bmod C\},\\
 \mathcal P_{a,b}&=\{-ab^{-1},-ba^{-1}\}\pmod H .
 \end{aligned}
$$
对任意 $r\in\mathcal R_H$，$r$ 是单位，两个多项式值互素，故 $N=(H,f(r)),C=(H,g(r))$ 给出唯一有向分拆，且 $(N,C)=1$。幂等元 $e=-(r+r^{-1})$ 也给出 $N=(e,H), C=(e-1,H)$。把这一拆分送入 T7，需要
$$
 N>C>0,\quad u^2=3N-2C,\quad v^2=2C-N,\quad u>v>0
$$
且 $u,v$ 为整数。满足时 $u,v$ 同奇偶，$a=(u+v)/2,\ b=(u-v)/2$ 即所求。两通道互素保证输入本原，且 $a,b$ 都是模 $H$ 的单位。若不满足，则此根不能是本文范围内的指定相位。

对通过上述判别的通道，定义
$$
 D(r)=P(r-r^{-1})\pmod H,\qquad d(r)=|[D(r)]_H|,
$$
其中 $[\cdot]_H$ 取居中整数代表，半周期两种取法绝对值相同。则有双射
$$
 D:\mathcal M_{N,C}\longrightarrow\{z\bmod H:z^2\equiv\Delta^2\bmod H\}.
 \tag{1}
$$
更精确地，
$$
 \boxed{\quad r\in\mathcal P_{a,b}\quad\Longleftrightarrow\quad
        d(r)^2=N^2-4(N-C)^2.\quad}
 \tag{2}
$$
右边只用整数，不取模。$D=-\Delta$ 对应原顺序 $(a,b)$，$D=+\Delta$ 对应交换后的顺序，因而判定时还可一并恢复顺序。

**证明。** 有向根在模 $N$ 上满足 $r^{-1}=-r$，在模 $C$ 上满足 $r^{-1}=-1-r$。所以 $D$ 两侧分别是 $2Pr$ 和 $P(2r+1)$。直接平方后分别为 $-4P^2$ 和 $-3P^2$，都与 $\Delta^2=N^2-4P^2$ 的相应模值相同。

对于 $p>3$ 且 $p\mid H$，$p\nmid\Delta$。否则 $a\equiv\pm b\bmod p$ 会令 $N\equiv 2b^2$ 且 $C\equiv b^2$ 或 $3b^2$，不能有任何一方被 $p$ 整除。又 $(P,H)=1$，所以在每个 $p^\nu\Vert H$ 上 $D$ 的上述仿射式单射。该素数幂下平方同余只有 $\pm\Delta$ 两根，因为 $p$ 不同时整除 $z-\Delta$ 和 $z+\Delta$，而两个指定相位已分别给出这两值。

在 2 和 3 处需另算。$2\nmid C,\ 3\nmid N$，而 $2\mid N$ 时 $a,b$ 均奇故 $2\Vert N$。$3\mid C$ 时 $3\mid a+b$，从 $C=(a+b)^2-3ab$ 得 $3\Vert C$。在这两个可能出现的素数处，$\Delta$ 均为零模该素数，有向根也各只有一个。综上 $(\Delta,H)=(6,H)$，且局部双射由中国剩余定理合成 (1)。因为 $C\ge3,\ 0<\Delta<N$，所以 $0<\Delta<H/2$，两指定相位不同。结合 (1) 即得 (2)。

该检验的输入含给定根，不需要枚举其余根。通道恢复、平方检测、求逆及居中比较都只需位长关于 $\log H$ 为多项式的整数运算。

## 3　第一或第二名，且反例不止一个

按 $r\leftrightarrow r^{-1}$ 分对，以 $d(r)$ 从小到大排列。(1) 保证每个绝对值对应一对且无单点，因 $N\ge5$ 必含某个大于 3 的素因子。令 $w=ab/N\in(0,1/2)$，则
$$
 \frac{\Delta^2}{H}=\frac{1-4w^2}{1-w}\le8-4\sqrt3<2 .
$$
最大值来自 $w=1-\sqrt3/2$，因有理输入不能取到它。由平方同余，任何比真相位幅度小的根都必须满足
$$
 d(r)^2=\Delta^2-H=ab(a^2-4ab+b^2).
 \tag{3}
$$
这至多再给一对。反过来，(3) 右边只要是正平方，两种符号都由 (1) 实现，且绝对值已在居中区间。它不可能为零，因为正整数比 $a/b$ 不可能为 $2+\sqrt3$。所以 (3) 是精确的失效判据。有更短根时，它的幅度满足
$$
 0<d(r)/\sqrt H<2-\sqrt3 .
$$
[椭圆曲线证明](elliptic.md)给出所有这样的 $(a,b)$，并证明该区间的两个端点都是极限点。

在 $H=91$，四个有向根 $18,44,60,86$ 的居中值依次为 $-44,-5,5,44$。在 $H=221$，对应 $55,81,191,217$ 的值为 $15,2,-2,-15$。前者的指定相位最短，后者的指定相位次短。若在合法通道中要求**全部有向根**都是指定相位，则只有 $(a,b)=(2,1)$。确实，$C>3$ 时 $C$ 也含大于 3 的素因子，(1) 至少给四根。$C=3$ 时由 $C=(a-b)^2+ab$ 得 $(2,1)$，仅两根。

## 4　计数时还须区分模数与有向通道

不同合法无序系数对可能有同一个模数 $H$。按正本原非对角范围，第一次发生在
$$
 2950935=2405\cdot1227=2045\cdot1443,
 \qquad (a,b)=(38,31),(43,14).
$$
四个指定相位分别为 $1523062,2873278$ 与 $210778,1098022$，两组由取 gcd 分开。最小性由[有限穷举](verify.py)的 `collision` 核对，因为 $H\ge a^4/2$，只须枚举 $a\le\lfloor(2\cdot2950935)^{1/4}\rfloor$，共出现 503 对合法输入。故[计数稿](population.md)分别标明按 $(H,r)$ 计或按系数对计。它还证明，在随机正本原系数对上，有向根数和完整根数的二进对数在主阶分别为 $2\log\log X$ 和 $3\log\log X$，二者具有明确的二维高斯极限。此处按全部合法系数对等权，无双素数条件。

## 5　精确复算

在本目录用 Python 3.10 以上标准库执行

```sh
python3 -BI -S verify.py | cmp - results.json
```

核对 $1\le H\le2048$ 全部 2098176 个余类上的根计数与判定，含 3782 个完整根和 11 对合法无序系数。另算曲线上前二十个正倍点、$a\le10^6$ 的平方参数穷举、九次倍点后的严格高度区间、$H\le300000$ 的总体计数，以及 $5\le p\le83$ 各素数处所有非零坐标对。有限数据仅作复算与明确边界的核对。下一问可在允许的模数重复情形下判定不同通道数的尾部，不应把按输入系数对采样的极限律直接转移到互异模数上。
