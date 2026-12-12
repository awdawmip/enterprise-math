# Cullen 秩九余差的五阶 $p$ 进特殊值

沿用 [Cullen 全幂次定理](../pi_nine/README.md) 的
$$
 b_n=2^{-32n}\binom{2n}n^8\binom{4n}{2n},\qquad
 W_M=\sum_{0\le n<M}b_n(43680n^4+20632n^3+4340n^2+466n+21).
$$
令 $p$ 为任意奇素数，$\epsilon=\mathbf1_{p=5}$，$s=9-\epsilon$。本篇用明确的插值分支记五阶特殊值，
$$
 Z_p(5)=\lim_{k\to\infty}\frac1{4p^k}
   \sum_{\substack{1\le u\le p^k\\p\nmid u}}u^{-4}.
$$

**定理。** 在前篇证明的整系数恒等式
$$
 W_{pM}-p^4W_M=p^sM^9 b_{pM}\ell_p(M)
$$
中，原点值为
$$
 \boxed{\ell_p(0)=195035136\,p^\epsilon Z_p(5).}
$$
特别对任意正整数 $d,N$，逐层除去整个端项后仍有
$$
 \boxed{\displaystyle
 \frac{W_{p^d N}-p^4W_{p^{d-1}N}}{(p^dN)^9\,b_{p^dN}}
 \equiv195035136\,Z_p(5)\pmod{p^{d+v_p(N)-\epsilon}}.}
$$
五进情形两端可有负一的赋值，同余指二者之差的赋值下界。对 $p\ge7$，例如有
$$
 W_{pM}\equiv p^4W_M+\frac{195035136}{5}\,B_{p-5}\,p^9 M^9 b_M
           \pmod{p^{10+9v_p(M)+v_p(b_M)}} .
$$
其中 $B_j$ 是 Bernoulli 数，最后一式用 $b_{pM}/b_M\equiv1\bmod p$。取 $M=1$，$b_1=3/2^{23}$，得
$$
 \boxed{W_p\equiv21p^4+\frac{279}{20}B_{p-5}p^9\pmod{p^{10}}}
 \qquad(p\ge7).
$$
故对 $p\ge7$，前篇的模 $p$ 常数消失当且仅当 $p=31$ 或 $p$ 整除 $B_{p-5}$ 的分子。

## 从差分到常数

1. [水平相消](horizontal.md) 从前篇的十五参 WZ 和精确差分出发。在求和方向 $Y=0$ 处保留 $Y^5$ 系数，得到四个半参数的差分方程。其原函数 $V$ 满足
   $V(0)=p^{s-4}\ell_p(0)/2^{19}$。
2. [第二个终止和](terminal.md) 将水平余项中的两个极点同时移动，利用 [Dougall 公式](https://dlmf.nist.gov/16.4.E10) 在一个零参数处的一阶导数，得到可独立计算的终止值。这个值与原函数在零点的关系由十四列整消元和每步多一位的收缩给出。结果是
   $V(0)=-60[t^5]J_h(t)=-1860[t^5]J_0(t)$。
3. [前篇对数原函数 (9) 的导数公式](../pi_nine/transfer.md) 取 $j=5$，给出
   $$
     [t^5]J_0(t)=-\frac{p^5}{20}
       \lim_{k\to\infty}\frac1{p^k}\sum_{\substack{1\le u\le p^k\\p\nmid u}}u^{-4}
      =-\frac{p^5}{5} Z_p(5).
   $$
   合并后 $2^{19}\cdot372=195035136$。前篇的 [式 (29)](../pi_nine/residue.md) 立即给出所列深层同余。

## 分支、有限精度与 Bernoulli 数

对非负偶数 $j$ 或 $j=-4$，令
$$
 A_k(j)=p^{-k}\sum_{\substack{1\le u\le p^k\\p\nmid u}}u^j .
$$
有统一的估计
$$
 A_{k+1}(j)-A_k(j)\in p^{k-\mathbf1_{p=3}}\mathbf Z_p .
$$
对每个 $u$ 的提升 $u+tp^k$ 展开。一次项含 $\sum_{t=0}^{p-1}t$，又因 $j-1$ 为奇数，$\sum_u u^{j-1}$ 由配对 $u,p^k-u$ 可被 $p^k$ 整除。二次项在 $p\ge5$ 时 $\sum t^2$ 含 $p$，在 $p=3$ 时保留一位损失。三次及以上项除去 $p^{k+1}$ 后至少有 $2k-1$ 位。故极限 $A(j)$ 存在。

对正偶数 $j$，Faulhaber 公式给 $A(j)=(1-p^{j-1})B_j$。取充分大的 $m$ 和 $j_m=p^m(p-1)-4$，在固定 $k$ 处逐项有 $u^{j_m}\to u^{-4}$。由统一估计，可交换两极限。因此
$$
 Z_p(5)=\frac14 A(-4)
       =\lim_{m\to\infty}-\frac{(1-p^{j_m-1})B_{j_m}}{j_m}.
$$
这是本文使用的 $p$ 进 zeta 插值规范。特别 $p=3,5$ 时 $Z_p(5)$ 的赋值为 $-1$，由首层和及统一估计即可判定。

对 $p\ge7$ 取模 $p$ 的原根 $g$。令 $S_j=pA_1(j)$，$j=-4,p-5$。利用 $u\mapsto gu\bmod p$ 置换 $1,\ldots,p-1$，有
$$
 (g^j-1)S_j\equiv
 p j g^{j-1}\sum_{u=1}^{p-1}u^{j-1}\lfloor gu/p\rfloor\pmod{p^2}.
$$
$g^j-1$ 为单位，两个 $j$ 模 $p-1$ 相同，故 $A_1(-4)\equiv(4/5) A_1(p-5)\bmod p$。由统一估计和 $A(p-5)$ 的值即得 $Z_p(5)\equiv B_{p-5}/5\bmod p$。这里 $B_{p-5}$ 的分母为单位，也可从低阶 Bernoulli 递推直接看出。

## 复算与来源

仅需 Python 3.10 以上标准库。在本目录执行

```sh
python3 -BI verify.py | cmp checked.json -
```

[程序](verify.py) 的 `algebra` 是公共核引理的有限证明，`dougall` 是二十五个精确有理和的附加检错。`diagnostics` 另用
$$
 Z_p(5)=\frac1{4p}\sum_{i=1}^{p-1}
   \sum_{r\ge0} (-p)^r\binom{r+3}3 i^{-4-r} B_r
$$
计算整常数 $195035136\,p^\epsilon Z_p(5)\bmod p^6$，和 [前篇的直接截断](../pi_nine/checked.json) 比对。上式在首位 $i$ 分类后按 $u=i+pt$ 展开，$t^r$ 的平均趋于 $B_r$。每个有限平均的赋值至少 $-1$，因为按长度 $p$ 的提升一次项含 $\sum t$，归纳得每层未平均的幂和至少含 $p^{k-1}$。故可逐项取极限，$r\ge8$ 的贡献已有六位。对 $31,37$ 还核对了前篇六点插值的整个常数项。[输出](checked.json) 区分该数值检错与有限证明。

本工作沿 [Guillera，arXiv:2312.16827v14，第 6 节](https://arxiv.org/pdf/2312.16827v14) 提出的高一位特殊值问题，针对该文首页 Cullen 的具体权给出明确常数和全幂次式。不将其推广到一般权，不主张文献优先权。归属 `EM-PI-POWER-SPECTRAL-SELECTOR`，R50 知情 Driver 作者研究 EM-DVR-3EFD0A，PORTABLE，待独立核验。无正式领取、状态变更、审查、准入或原生实验。
