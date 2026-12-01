# 反射配对改进原固定核的有限高度支付

日期：2026-12-01（Asia/Hong_Kong）。本文件为父研究线的作者分支推导与复算。
范围：继续已有 P000 / Heartbeat X6 固定原生轴上的辅助标量观察；使用原
\(\Omega_x\)、全部整数背景、普通素数、真实端点和 \(1/n\) 权。

## 1. 可独立使用的结果

令

\[
\Omega_x(t)=\begin{cases}
2-2x/t,&x<t\le2x,\\
4x/t-1,&2x<t<4x,\\
0,&\text{其余},
\end{cases}\qquad
G(x)=\sum_{n\ge1}\Omega_x(n)-\sum_p\Omega_x(p)\log p.
\]

对同一原核，本分支证明

\[
\boxed{G(x)>\frac{\sqrt x}{50}\quad
\text{对全部实数 }1\le x\le1.25\cdot10^{20}.}
\tag{1}
\]

原第12轮已经认证的 \([1,3\cdot10^{19}]\) 保留其证据，本轮只增加一个
与之重叠的闭区间 \([10^{18},1.25\cdot10^{20}]\)。新段的安全归一化下界为

\[
\frac{G(x)}{\sqrt x}>
0.02003860005942781206453794255660770>\frac1{50}.
\tag{2}
\]

核心改进是将旧未知高谱费用 \(12xR_H\) 改为
\((6x+3)R_H\)。低谱恢复费用也可由 \(4\sqrt2R_H\) 改为
\(\sqrt2R_H/(6H^2)\)。式 (1) 的端点在仍使用旧低谱恢复界时也成立，
其对应安全下界为 \(0.02003860004268659608\)。

## 2. 继承的准确分解

保持第12轮的

\[
q^*(y)=y(1+\gamma_E-\log y)+\sum_{n\le y}(y/n-1)\Lambda(n),
\]

\[
T(x)=3q^*(2x)-q^*(4x)-2q^*(x),\qquad
G(x)=T(x)-K(x)+Q(x),\qquad |K(x)|\le2.
\]

这里 \(Q(x)=\sum_{p,j\ge2}\Omega_x(p^j)\log p\ge Q_2(x)\)。
完整道路具有绝对收敛展开

\[
q^*(y)=\log(2\pi)+\sum_\rho c_\rho y^\rho-\mathcal T(y),
\quad c_\rho=\frac1{\rho(1-\rho)},
\quad \mathcal T(y)=\sum_{j\ge1}\frac{y^{-2j}}{2j(2j+1)}.
\]

零点按重数计。对 \(\rho=\beta+i\gamma\)，有
\(0<\beta<1\)、\(\Re c_\rho>0\)、\(|c_\rho|\le\gamma^{-2}\)。
第12轮的完整道路在 1、2 处恒等式给出

\[
C_T=\Re\sum_\rho c_\rho\left(3\sqrt2-2\sqrt2\,2^\rho\right)
=\sqrt2[3\log3-\gamma_E-\log(4\pi)].
\tag{3}
\]

已认证的平方主项余量保持为

\[
\delta_*=(6\sqrt2-8)-C_T
>0.21997921744308347363772603210364505.
\tag{4}
\]

## 3. 高谱反射配对

非平凡零点多重集在
\(\rho\mapsto\rho^\dagger=1-\overline\rho\) 下不变。
对应两点有相同 \(\gamma\)、相同 \(|c_\rho|\)，且
\(c_{\rho^\dagger}=\overline{c_\rho}\)。
这一 involution 在临界线上可以有不动点；下列半和写法自动正确计数。

固定实数 \(x\ge1\)，记

\[
f_x(b)=3(2x)^b+(4x)^b+2x^b\qquad(0\le b\le1).
\]

\(f_x\) 是凸函数。由凸函数位于端点弦下方，

\[
f_x(b)+f_x(1-b)\le f_x(0)+f_x(1)=6+12x.
\tag{5}
\]

原三点乘子满足

\[
\left|x^\rho(3\,2^\rho-4^\rho-2)\right|\le f_x(\beta).
\]

令 \(\mathcal H=\{\rho:|\gamma|>H\}\) 和
\(R_H=\sum_{\mathcal H}\gamma^{-2}\)。绝对收敛允许重排，故

\[
\begin{aligned}
\left|\sum_{\mathcal H}c_\rho x^\rho
 (3\,2^\rho-4^\rho-2)\right|
&\le\sum_{\mathcal H}|c_\rho|f_x(\beta)\\
&=\frac12\sum_{\mathcal H}|c_\rho|
 [f_x(\beta)+f_x(1-\beta)]\\
&\le(6x+3)R_H.
\end{aligned}
\tag{6}
\]

这里保留整个零点集的反射对称性；不要求未知高零点位于临界线。

## 4. 低谱恢复的四阶尾

假设已验证 \(|\gamma|\le H\) 的零点均在临界线上。低谱的正幅值和为

\[
A_H=\sum_{|\gamma|\le H}c_\rho
 [3\sqrt2-4\cos(\gamma\log2)]\ge0.
\]

低谱三点量因此大于等于 \(-\sqrt x A_H\)。下面改进由式 (3) 恢复
\(A_H\) 时对高尾的支付。

写 \(c_\rho=u+iv\)，则 \(u>0\)，且直接计算给出

\[
\frac{|v|}{u}=
\frac{|\gamma|\,|2\beta-1|}{\gamma^2+\beta(1-\beta)}
\le\frac1{|\gamma|},\qquad u\le\gamma^{-2}.
\tag{7}
\]

令 \(r=2^\beta\)、\(s=2^{1-\beta}\)、\(t=\gamma\log2\)。
由 \(1\le r,s\le2\)、\(rs=2\)，有
\(r+s\le3\)、\(|r-s|\le1\)。定义

\[
D_\rho=\Re\{c_\rho(3\sqrt2-2\sqrt2\,2^\rho)\}.
\]

同一反射对的和准确等于

\[
D_\rho+D_{\rho^\dagger}
=2\sqrt2\{3u-u(r+s)\cos t+v(r-s)\sin t\}.
\]

所以

\[
\begin{aligned}
D_\rho+D_{\rho^\dagger}
&\ge2\sqrt2\left[3u-
\sqrt{u^2(r+s)^2+v^2(r-s)^2}\right]\\
&\ge2\sqrt2[3u-\sqrt{9u^2+v^2}]\\
&\ge-\frac{\sqrt2\,v^2}{3u}
\ge-\frac{\sqrt2}{3\gamma^4}.
\end{aligned}
\tag{8}
\]

倒数第二步使用 \(\sqrt{a^2+b}\le a+b/(2a)\)，其中 \(a=3u>0\)。
对全体高零点求半和并使用式 (3)，得到

\[
\boxed{A_H\le C_T+\frac{\sqrt2}{6}
\sum_{|\gamma|>H}\gamma^{-4}
\le C_T+\frac{\sqrt2}{6H^2}R_H.}
\tag{9}
\]

平凡零点三点尾仍逐项为正，沿用第12轮符号论证。

## 5. 新有限高度转移式

如果整个 \([\sqrt x,2\sqrt x]\) 上满足
\(|\vartheta(t)-t|\le\epsilon t\)，已有平方核分部积分给出

\[
Q_2(x)\ge(6\sqrt2-8-2\sqrt2\epsilon)\sqrt x.
\]

结合式 (6)、(9) 与 \(|K|\le2\)，得到

\[
\boxed{\frac{G(x)}{\sqrt x}\ge
\delta_*-2\sqrt2\epsilon
-\left(6\sqrt x+\frac3{\sqrt x}+\frac{\sqrt2}{6H^2}\right)R_H
-\frac2{\sqrt x}.}
\tag{10}
\]

若只使用式 (6)，仍可把旧式中的 \(12\sqrt x\) 换为
\(6\sqrt x+3/\sqrt x\)，保留旧低谱项 \(4\sqrt2 R_H\)。

## 6. 常数与闭区间的精确支付

继续取 \(H=3\cdot10^{12}\)，不更改 Platt–Trudgian 的验证输入。
Rosser 双边计数界及第12轮的分部积分给出

\[
R_H\le\frac{\log(H/(2\pi))+1}{\pi H}
+\frac{2.32\log H+6.932}{H^2}.
\tag{11}
\]

本分支用有限有理级数认证
\(\log H<28.73\)、\(\log(2\pi)>1.8378\)、\(\pi>3.14159\)，
从而

\[
R_H<2.959456835559601\cdot10^{-12}.
\tag{12}
\]

在新段 \(10^{18}\le x\le125000000000000000000\) 上，统一使用

\[
10^9\le\sqrt x\le11180340000,\quad
\log\sqrt x>20,\quad \epsilon\le\frac{0.2}{20^2}=\frac1{2000}.
\]

Dusart 阈值 \(3,594,641\) 在全段满足。所用 \(\sqrt2\) 的有理上界为
1.4142135623731，其平方严格大于 2。全部支付以 Fraction 精确计算：

| 费用 | 全区间安全上界 |
|---|---:|
| 素数平方误差 \(2\sqrt2\epsilon\) | 0.0014142135623731 |
| 反射高谱 \((6\sqrt x+3/\sqrt x)R_H\) | 0.198526401821282561574 |
| 低谱恢复 \(\sqrt2R_H/(6H^2)\) | \(7.750563\cdot10^{-38}\) |
| 完整整数背景 \(2/\sqrt x\) | 0.000000002 |

从式 (4) 扣除这些费用，得到式 (2)。旧区间与新段在
\([10^{18},3\cdot10^{19}]\) 重叠；因此式 (1) 没有接合缺口。

## 7. 其他固定倍率的直接推广

对前驱固定倍率 \(a>1\) 的同类道路三点核，仍设其平方主项减低谱质量
为 \(\delta(a)\)。同样的配对推导给出高谱费用

\[
\frac{a+1}{a-1}(ax+1)R_H
\]

及低谱恢复费用

\[
\frac{\sqrt a(a-1)}{2(a+1)H^2}R_H.
\]

因为相应正包络为
\(f_{a,x}(b)=[(a+1)(ax)^b+(a^2x)^b+ax^b]/(a-1)\)，
其端点平均准确为 \((a+1)(ax+1)/(a-1)\)。低谱证明把式 (8) 中的
\(r+s\le3\)、\(|r-s|\le1\) 换为
\(a^\beta+a^{1-\beta}\le a+1\)、
\(|a^\beta-a^{1-\beta}|\le a-1\)。因此

\[
\frac{G_a(x)}{\sqrt x}\ge\delta(a)-2\sqrt a\epsilon
-\left[\frac{a+1}{a-1}\left(a\sqrt x+\frac1{\sqrt x}\right)
+\frac{\sqrt a(a-1)}{2(a+1)H^2}\right]R_H
-\frac2{\sqrt x}.
\tag{13}
\]

式 (1) 使用的始终是 \(a=2\)，没有把另一倍率的上端计入原核。

## 8. 复算与外部依据

执行：

```bash
python3 certify_reflected_tail.py --prior-certificate PATH/finite_height_certificate.json
```

固定前驱 SHA-256 为
`063d29cb31979cb2b717767310d5bce6b1b9f28ed6bb7deb8f990fec9ef415c7`。
程序只回读前驱证书，不执行其程序。输出
`reflected_tail_certificate.json`；全部小数向外舍入。
本分支新计算费用是两条12项 arctan 级数与三条100次 exp 多项式，
没有新增素数筛、素数对数、零点求值或厚度观察。

外部条款在本次分支重新打开作者论文核对：

1. Platt–Trudgian, *The Riemann hypothesis is true up to 3·10^12*,
   Theorem 1（PDF 第2页）：验证高度 3,000,175,332,800。
   <https://arxiv.org/pdf/2004.09765>
2. Faber–Kadiri, *New bounds for ψ(x)*, Theorem 1.5（PDF 第3页）：
   \(T\ge2\) 的 Rosser 计数界，主项常数 \(7/8\)，误差系数
   0.137、0.443、1.588。
   <https://www.cs.uleth.ca/~kadiri/articles/New-Bounds-for-Psi-Math-Comp-Faber-Sept2013.pdf>
3. Dusart, *Estimates of some functions over primes without R.H.*,
   Theorem 5.2（PDF 第4页），\(k=2,\eta_k=0.2,x_k=3,594,641\)。
   <https://arxiv.org/pdf/1002.0442>

本结果是同一有限高度输入下的解析转移加强及作者精确算术核验。
实际无界负例计数、单侧能量上界与原道路骨架控制仍由父研究线接续。
