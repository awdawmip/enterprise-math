# 标准化余差在 $p=1601$ 的额外分支

本篇沿用[主文](README.md)的记号，给出定理三的证明。有限计算均使用[程序](verify.py)，输出列在[证书](verification.json)。

## 1. 任意精度的系数恢复

给定素数 $p\ge5$ 与整数 $d\ge1$，取 $n$ 为使 $B_p(n)\ge d$ 的最小正整数。由[式 (1)](README.md)，$\ell\bmod p^d$ 为次数小于 $n$ 的多项式。我们用前 $n$ 个正整数处的原始截断，将全部系数恢复至该精度，允许 $n>p$。

在整数点 $1,\ldots,n$ 作插值。高次单项式的插值等于模 $\prod_{j=1}^n(y-j)$ 的余式，故插值不使单个单项式产生分母。高次尾项逐系数被 $p^d$ 整除，又趋于零，故全部插值余式之和也被 $p^d$ 整除。插值时若以已约化的数值为输入，仍需为 Newton 前向差分除以 $j!$ 预留 $h=\nu((n-1)!)$ 位，故先取每个整数点的值至模 $p^{d+h}$。

`grid` 中令 $t=\lfloor\log_p(2n)\rfloor$，对 $1\le M\le n$ 有
$$
 \nu(M)\le t,\qquad
 \nu(b_{pM})=\nu(b_M)=7\nu\binom{2M}M\le7t .
$$
最后一式由阶乘的逐层计数得到，每层至多进一位。故原式分子 $W_{pM}-\chi p^3 W_M$ 取到模 $p^{d+h+7+14t}$ 足够。程序使用原始项比
$$
 b_{j+1}/b_j=\left((2j+1)/(j+1)\right)^7 /8192,
$$
把赋值与单位分开更新，累计到 $pn$。分母 $(pM)^7 b_{pM}$ 中的全部 $p$ 因子先在分子中核对整除，再对单位取逆。`interpolate` 用升序整数点的 Newton 差分求普通系数。

## 2. 排查与例外系数

`screen` 对 $7\le p\le1601$ 的全部 249 个素数取 $d=3$，输出 $c_p$。$p=7$ 用四个点，$p\ge11$ 用三个点。唯一的零为 $1601$。该表给出每个素数与首位，未对表外素数作全称判断。

以下固定 $p=1601$。`exceptional` 用 $d=10$，由十个整数点求 $\ell$ 的全体系数模 $p^{10}$，低次部分给
$$
 \ell(0)\equiv1587\bmod p,\qquad
 \frac{[y]\ell}{p^2}\equiv793\bmod p,\qquad
 \frac{[y^2]\ell}{p^2}\equiv306\bmod p.
$$
这里第一、二次系数均被 $p^2$ 整除。求 $[x^2]L$ 时独立用[水平逆平方和 (19)](../pi_seven_residue/axis.md)，
$$
 L(1,0)=\frac{1024}{p^2}
       \sum_{\substack{1\le j\le4p\\p\nmid j}}\frac{\chi_4(j)}{j^2}
      \equiv1105628172\pmod{p^3},
$$
$\chi_4$ 为模四奇特征，和先算到模 $p^5$。因 $L$ 关于 $x$ 偶且 $B_p(3)=3$，这一结果减去 $\ell(0)$ 后除以 $p^2$，得到 $[x^2]L/p^2\equiv526\bmod p$，即[主文式 (5)](README.md)。[低次公式 (17)](low.md)给出第二次齐次部分的另一路检验。

## 3. 两个单根

有
$$
 G(y):=\frac{\ell(y)-\ell(0)}{p^2y}\equiv793+306y\bmod p
 \quad\text{于 }\mathbf Z_p\langle y\rangle .
$$
线性系数为单位，故 Hensel 引理给出唯一根 $\alpha\equiv1499\bmod p$。`exceptional` 的 `zeros` 按模 $p^j$ 列出该根，$1\le j\le8$。每次用 $306$ 的逆提升一位，程序另在新模数下核对代值为零。精度来自 $\ell$ 的十位系数。把 $G$ 在 $\alpha$ 处平移得到
$$
 \ell(y)-\ell(0)=p^2 y(y-\alpha)U(y),\qquad
 U(y)\equiv306\bmod p
$$
且 $U$ 的全部系数整。由此直接得到[式 (6)](README.md)。对筛查表中其他素数，(4) 则给出精确赋值 $1+\nu(M)$。

## 4. 双变量的等值集

由[式 (5)](README.md)与 $x$ 偶性，可以写成
$$
 \frac{L(x,y)-L(0,0)}{p^2}=y(y-\alpha)U(y)+x^2 V(x,y),
 \qquad V\equiv526\bmod p.
$$
因 $526/306\equiv211\bmod p$，可在双变量整级数中取平方根
$$
 X=x\sqrt{\frac{V(x,y)}{211U(y)}},\qquad Y=y-\alpha/2 .
$$
取同余一模 $p$ 的支，二项式级数收敛。固定 $y$ 时 $X=x+p f(x,y)$，其中 $f$ 是整系数限制幂级数，所以在每层模 $p^s$ 都是双射，每次提升一位时斜率为一模 $p$。于是有精确式
$$
 \frac{L(x,y)-L(0,0)}{p^2 U(y)}
      =Y^2+211 X^2-(\alpha/2)^2 .
$$
因 $(-211)^{800}\equiv-1\bmod1601$，模 $p$ 的二次型是 $\mathbf F_{p^2}/\mathbf F_p$ 的范数。右边设为零时目标范数非零。有限域乘法群循环，故模 $p$ 恰有 $p+1$ 组解。每组解的两个偏导至少一个为单位，升一层恰有 $p$ 个提升。因此对每个 $s\ge1$，
$$
 \boxed{\displaystyle
 \#\{(x,y)\bmod p^s:\ L(x,y)\equiv L(0,0)\bmod p^{s+2}\}
      =(p+1)p^{s-1}.}
$$
该条件只依赖这两个模 $p^s$ 的剩余类，因为差除以 $p^2$ 后是整级数。

## 5. 高次首位的复查

`examples` 用第 1 节的原始截断法复核若干较深次数。以 $p=5$ 为例，求至模 $5^{470}$，使用 $627$ 个点。次数 $1,21,121,621$ 的最低赋值分别为 $0,15,90,465$，首位为 $3,2,3,2$，符合[式 (2)](README.md)。$p=7$ 的次数 $3,45,339$ 分别给出赋值 $2,37,282$，首位 $4,3,4$。输出 `powers.records` 中各行的摘要对全部升幂系数的最小非负代表列表使用 `json.dumps(rows,separators=(',',':'))` 的 UTF-8 字节串计算 SHA-256。`screen` 对完整二维表采用同一编码。
