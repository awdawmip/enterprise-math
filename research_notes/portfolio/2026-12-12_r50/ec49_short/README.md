# EC49 短窗的稠密侧下移到 $17/30+\varepsilon$

母题 63，关联[真实锚素数分母任务](../../../../research_tasks/RS-EC49-PRIME-DENOMINATOR-FAMILY-20261122.md)。采用[此前 EC49 作者稿](../ec49/README.md)的真实锚、行列式负一分支及一次相位转换。本稿证明此前稠密侧在 $17/30+\varepsilon$ 至 $7/12$ 之间缺少的小模数估计。由此，稠密和稀疏两侧可使用同一短窗门槛。证明不假设 GRH。外部解析定理和无效常数见[来源](sources.md)。

## 1. 小模数估计

记 $L=\log x$。固定 $\varepsilon>0$，置
$$
 e_0=\min(\varepsilon,1/60),\qquad
 Q=x^{e_0/16},\qquad
 x^{17/30+\varepsilon}\le\ell\le x/2,\qquad
 I=(x-\ell,x+\ell).
$$
当区间非空时令 $x\to\infty$。对每个固定 $A>0$ 有
$$
 \boxed{\displaystyle
 \sum_{q\le Q}\max_{(r,q)=1}\sup_{J\subset I}
 \left|\sum_{\substack{p\in J\\p\equiv r\bmod q}}\log p
              -\frac{|J|}{\varphi(q)}\right|
 \ll_{\varepsilon,A}\ell L^{-A}.} \tag{1}
$$
$p$ 遍历素数，$J$ 遍历子区间，可任取是否含端点。误差以外层窗口的半宽计。模数上限中的小正幂随 $\varepsilon$ 缩小。较长窗仍可沿用[此前稿 (8)](../ec49/README.md)中较大的固定模数范围。

三个步骤给出证明。

1. [检测 Dirichlet 零点](detector.md)。在长度 $T^{14/25}$ 处指数平滑截断，一个四次矩估计先消去有固定幂余量的分支。剩余多项式可取整数次幂，把长度一律放到 $[T^{10/13},T^{15/13}]$。
2. [大值和零点密度](density.md)。离实部 1 较远时，用 Guth–Maynard 的任意有界系数大值定理，逐特征处理的小幂损失可以吸收。接近 1 时，所有本原特征共用去掉特征后的同一组系数，合成一个矩阵。用周期和与二阶导数估计绝对行和，直接得到只损对数的联合计数。这里不能将单个 $\zeta$ 函数的零点密度结论当成一个特征族的结论。
3. [回到区间](interval.md)。取 $T=x^{13/30-e_0/2}$，先对所有本原特征合计，再保留导子提升得到的 $1/\varphi(d)$。只对至多对数幂的导子使用含 Siegel 定理的小模数输入。端点在零点展开后已经消去，所以 (1) 可以在每个模数内取最坏区间。

## 2. 对实际锚的推论

以下 $B,D,a,b$ 取整数。记
$$
 \mathcal A_B=\{(a,b): B<b\le2B,\ 1\le a<b,\ (a,b)=1\},\qquad
 M_B=|\mathcal A_B|,\qquad 2\le B\le x/5 .
$$
对 $p\in I$，仅当
$$
 h=(ap-1)/b\in\mathbb Z_{>0},\qquad n=p-h>0,\qquad
 C_{11}(h,n)=P_{10}(h,n)\mathbf1_{9h+10n\not\equiv0\bmod11}=1
$$
时计为覆盖。记 $\delta_{a,b}$ 为模 $110b$ 的允许单位分母比例，按[原相位和分类](../ec49/README.md)取值。特别地 $9/(20\varphi(b))\le\delta_{a,b}\le3/(4\varphi(b))$。定义
$$
 W_{a,b}=\sum_{p\ {\rm 覆盖}\ (a,b)}(\log p)(1-|p-x|/\ell)_+,\quad
 E_{a,b}=W_{a,b}-\delta_{a,b}\ell,\qquad
 \lambda=\frac{\ell}{B L}.
$$
令 $C_B$ 为被至少一枚素数覆盖的不同锚数。在本稿第 1 节的短窗范围内，下列各式成立。

- 对每个 $A>0,\ \tau>0$，全段约分锚有
$$
 \frac1{M_B}\#\{(a,b)\in\mathcal A_B:|E_{a,b}|\ge\tau\delta_{a,b}\ell\}
 \ll_{\varepsilon,A}\tau^{-2}(L^{-A}+BL/\ell). \tag{2}
$$
- 改取 $B<b\le B+D$，$\log^2(2B)\le D\le B$，以该段实际锚数归一化时，右端可取
$$
 \ll_{\varepsilon,A}\tau^{-2}
 \left(L^{-A}+\frac L D+\frac{B^2L}{D\ell}\right).
$$
- 对 $220B\le Q$，除至多 $O_{\varepsilon,A}(B L^{-A}/\tau)$ 个分母 $b$ 外，每个其余分母的全部锚都满足 $|E_{a,b}|<\tau\delta_{a,b}\ell$。
- 一致有
$$
 \frac{C_B}{M_B}\asymp_\varepsilon\min(1,\lambda).
$$
当 $\lambda\to\infty$ 时比例趋于一。当 $\lambda\to0$ 时，比例渐近于 $(4\pi^2/33)\lambda$，这一端沿用此前的稀疏证明。并未确定固定正 $\lambda$ 时的精确覆盖率曲线。

**推导。** 先以 (1) 对对称子区间作平均，因
$$
 (1-|t-x|/\ell)_+
 =\frac1\ell\int_0^\ell\mathbf1_{|t-x|<u}\,du ,
$$
得到[此前证明 (8)](../ec49/README.md)所需的 tent 估计。若某个锚坏，则对应的单位类中至少一类的误差达到 $\tau\ell/\varphi(110b)\ge\tau\ell/(220B)$，不同 $b$ 给出不同模数，得第三条。

对所有 $B$，取 $R=L^{A+2}<Q$。原证明第 3.2、3.3 节用到的短窗输入只有导子 $d\le R$ 的任意对数幂节省及 $\sum_{p\in I}(\log p)^2\ll\ell L$。前者对单位类求和，至多损 $R$，以 (1) 取更大的固定 $A$ 即可。后者取 $q=1$。窗内 $p>2B$ 且 $p>11$，所以原来的不交投影、精确重复数及大筛仍全数适用。按该文 (9)–(13) 即得前两条。最后一条中，$B\ge\sqrt x L^3$ 已由该文第 4 节在这里的短窗范围内证明。若 $B<\sqrt x L^3$，则 $BL/\ell\to0$，用 (2) 取 $\tau=1$ 即可。

## 3. 靠近分母上限

例如固定 $17/30<\gamma<1,\ \nu>0$，取
$$
 B=\lfloor H^\gamma\rfloor,\qquad
 \ell=B(\log H)^{1+\nu},\qquad x=H-\ell .
$$
选取 $0<\varepsilon<\gamma-17/30$，由 (2) 得除 $O_{\gamma,\nu}((\log H)^{-\nu})$ 比例的锚外，各锚在 $(H-2\ell,H)$ 有合规素数。取不超过 $H$ 的最大合规行列式负一素数 $p_*$。它大于 $H/2$，故按此前稿第 5 节，行列式绝对值至少二的左侧分数均不能更近。其距离满足
$$
 0\le \frac1{bp_*}-\frac1{bH}<\frac{4\ell}{bH^2}
 \le\frac{4(\log H)^{1+\nu}}{H^2}.
$$
这里的几乎全锚结论覆盖了此前未能达到的 $17/30<\gamma\le7/12$。没有把例外比例估计改写为逐锚保证。

---

R50，知情 Driver `EM-DVR-3EFD0A` 作者线，子代理 weil 推导和复算。未作正式独立审查，不改变冻结材料、状态和 P000 适用边界。有限核对见[程序](verify.py)和[输出](checked.json)，范围及复算命令见[来源说明](sources.md)。
