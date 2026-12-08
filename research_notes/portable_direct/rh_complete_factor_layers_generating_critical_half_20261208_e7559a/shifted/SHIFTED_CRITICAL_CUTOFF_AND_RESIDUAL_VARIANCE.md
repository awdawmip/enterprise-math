# 平方根截断的标量调节：混合首项可消去，三因子能量仍有正下限

日期：2026-12-08。作者分支：`/root/full_triprimes`；问题及候选系数由
root 提出。本篇沿用同一作者团队与原固定轴辅助标量观察。依赖同轮
critical 分支已经完成的真实互素反演和完整临界三因子定理，不改变
原核、普通素数、端点、轮积或因子重数。

## 1. 对象和结论

仍令 \(L=\log X\)、\(z=L/60\)、\(W=\prod_{p\le z}p\)，但在一个
观察窗内预先固定实参数 \(\xi\)，取
\[
R_\xi=\lfloor e^\xi\sqrt X\rfloor.
\tag{1.1}
\]
真实除数权 \(L_{R_\xi}(n)\) 保留其全部内层互素条件。
记 \(s=\log2\)、\(Z=\zeta(2)=\pi^2/6\)，并定义
\[
A_{3,\xi}(x)=\sum_{\substack{\nu(n)=3\\(n,W)=1}}
L_{R_\xi}(n)\Omega_x(n),\qquad
P_\xi(x)=\sum_p(h_{R_\xi}-\log p)\Omega_x(p).
\tag{1.2}
\]
其中 \(\nu\) 含重数；活跃普通素数最终均大于 \(R_\xi,W\)，所以
(1.2) 的普通素数组与真实保留源定义相同。\(R_\xi\) 在窗内不随
观察位置 x 改变。

对任何预先固定的 \(C>0\)，下面展开均匀于 \(|\xi|\le C\)、
\(1/2\le t\le2\)：
\[
\boxed{
\frac{A_{3,\xi}(Xt)}{Xt}
=\frac{Zs}{L}\{\log t-b(\xi)\}+o_C(1/L),
\quad b(\xi)=2(c_S+\xi)+1-\frac52s.
}
\tag{1.3}
\]
设原外窗配对为
\[
\langle U,V\rangle_\chi^c
=\int_0^\infty\chi(x/X)\frac{U(x)V(x)}{x^2}\,dx,
\quad E_\chi^c(U)=\langle U,U\rangle_\chi^c,
\]
并以原闭整数和定义 \(\langle U,V\rangle_\chi^{\mathbb Z}\) 及
\(E_\chi^{\mathbb Z}\)。定义
\[
\boxed{\xi_*=-c_S-\frac{19}{24}+\frac74s,}
\qquad
V_\chi=2s-\frac32s^2-\frac{119}{192}>0.
\tag{1.4}
\]
则两种配对都满足
\[
\boxed{
2\langle P_\xi,A_{3,\xi}\rangle_\chi
=\frac{\pi^2s^2}{2}(\xi-\xi_*)\frac X L+o_C(X/L),
}
\tag{1.5}
\]
以及
\[
\boxed{
\frac{L^2}{X}E_\chi(A_{3,\xi})
=Z^2s^2\left[V_\chi+3(\xi-\xi_*)^2\right]+o_C(1).
}
\tag{1.6}
\]

因此对固定 \(\xi=\xi_*\)，普通素数—三因子混合项的 \(X/L\)
首个系数为零；混合项为 \(o(X/L)\)，并未证明整个混合项恒为零。
三因子自身的能量却有精确的最小极限
\[
\boxed{
\inf_{\xi\in\mathbb R}\lim_{X\to\infty}
\frac{L^2}{X}E_\chi(A_{3,\xi})
=M_*:=Z^2s^2V_\chi
=\frac{\pi^4s^2}{36}V_\chi.
}
\tag{1.7}
\]
这个下确界在唯一固定值 \(\xi_*\) 处取得。
本轮有理证书认证
\[
\boxed{
0.0595707510972376387606012375802846040454
<M_*<
0.0595707510972376387606012375802846040455.
}
\tag{1.8}
\]
因 (1.6) 的紧参数一致性已经支付，对任何有界的真实选择
\(\xi=\xi(X)\)，还有效地得到
\[
\liminf_{X\to\infty}\frac{L^2}{X}E_\chi(A_{3,\xi(X)})\ge M_*.
\tag{1.9}
\]
本文不处理无界的 \(\xi(X)\)，也不允许在同一窗内按 t 改变截断。

## 2. 实际算术展开对固定有界标量移位的一致延伸

本节从 `../critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md` 的实际证明
逐项检查参数依赖，不把“把 \(c_S\) 换成 \(c_S+\xi\)”当作未经证明
的形式代换。

固定 \(|\xi|\le C\) 与源区间 \([aX,bX]\)，\(0<a<b<\infty\)。有
\[
\log R_\xi=\tfrac12L+\xi+O_C(X^{-1/2}),\qquad R_\xi\asymp_C\sqrt X.
\tag{2.1}
\]
critical 的真实局部反演给所有活跃平方自由除数
\[
\lambda_d=\mu(d)\left[\log(R_\xi/d)+c_S+
\sum_{p\mid d}\frac{\log p}{p}\right]
+O_3((R_\xi/d)^{-1/4}).
\tag{2.2}
\]
其常数与 \(R_\xi\) 无关，因而可沿整个参数紧集使用。

对三个互异素因子，\(V_3(1/2;\alpha)=0\) 及 Lipschitz 性给
\[
\left|\sum_{d\mid n,d\le R_\xi}\mu(d)\log(R_\xi/d)\right|
\le8|\log R_\xi-\tfrac12\log n|=O_{C,a,b}(1).
\]
式 (2.2) 的其余有限项也一致有界，故
\(|L_{R_\xi}(p_1p_2p_3)|=O_{C,a,b}(1)\)。这里包括截断相等的端点。

仍取 \(T=L^{16}\)。若存在真除数 \(d\in[R_\xi/T,TR_\xi]\)，它是
单素数或两个素数的积；在后一种情形，其互补素数 \(n/d\) 位于
\([c_{C,a,b}\sqrt X/T,C_{C,a,b}\sqrt X T]\)。因此所有坏点都有
一个素因子落在该扩大壳层。该壳层的素数调和质量为
\(O_{C,a,b}((1+\log T)/L)\)；其余半素数计数与 critical 证明一样，
给出一致坏点数量
\[
O_{C,a,b}(X(\log L)^2/L^2).
\tag{2.3}
\]
每个坏点的真实系数及下述中心主式只付 \(O_{C,a,b}(1)\)，不会
额外乘 L。

对好点，\(R_\xi/\sqrt n\) 一致处于一个固定正紧区间，且
\(T\to\infty\)。所以除数截断 \(d\le R_\xi\) 与 \(d<\sqrt n\)
的活跃集合相同。在中心域 \(p_3^2<n\) 中，空集及三个单点活跃，
其主式为
\[
\log n-2\log R_\xi-2c_S-\sum_i\frac{\log p_i}{p_i}
=\log(n/X)-2(c_S+\xi)
-\sum_i\frac{\log p_i}{p_i}+O_C(X^{-1/2}).
\tag{2.4}
\]
外域的活跃集合为 \(1,p_1,p_2,p_1p_2\)，对数、常数和全部局部
\(\log p/p\) 修正都准确抵消。好点活跃尾至多 \(O(T^{-1/4})\)，
全体局部修正仍为 \(O(X(\log L)^3/L^2)\)。因此 critical 的绝对
误差归约一致延伸为
\[
\sum_{\substack{n=p_1p_2p_3\in[aX,bX]\\p_1<p_2<p_3,\ p_i>z}}
\left|L_{R_\xi}(n)-\mathbf1_{p_3^2<n}
\{\log(n/X)-2(c_S+\xi)\}\right|
\ll_{C,a,b}\frac{X(\log L)^3}{L^2}.
\tag{2.5}
\]

重复因子的支付也一致。对 \(p^2q\)，取固定的足够小
\(c=c(C,a)>0\)，使 \(p\le cX^{1/4}\) 强制 \(q>R_\xi\)。此时
实际区间恒等式仍给 \(0\le L_{R_\xi}(p^2q)\ll\log p+1\)，求和
费用 \(O_{C,a,b}(X/L^2)\)。剩下 \(p>cX^{1/4}\) 的粗计数费用为
\(O_{C,a,b}(X^{3/4}L)=o(X/L)\)，包含 \(p^3\)。

中心域 \(\max\alpha_i<1/2\) 及其密度 \(J=\pi^2/12\) 没有改变。
critical 已证明其对固定 BV 范数族的一致测度极限。现在使用的权
\(f(u)[\log u-2(c_S+\xi)]\) 在 \(|\xi|\le C\) 上仍有共同 BV
上界。因此
\[
\boxed{
\sum_{\substack{\nu(n)=3\\(n,W)=1}}L_{R_\xi}(n)f(n/X)
=-\frac{ZX}{L}\int f(u)
\left(c_S+\xi-\tfrac12\log u\right)du+o_C(X/L),
}
\tag{2.6}
\]
对上述整个权族和参数紧集均匀。
这也给活跃三因子绝对源总量 \(O_C(X/L)\)。

对原核，准确矩为
\(\int\Omega_1(v)dv=2s\)、
\(\int\Omega_1(v)\log v\,dv=5s^2-2s\)。
把 \(f_t(u)=\Omega_t(u)\) 代入 (2.6)，得到 (1.3)。普通素数部分
的同一 BV 部分求和给
\[
P_\xi(Xt)/(Xt)=-s+O_C(1/L)
\tag{2.7}
\]
在所述闭窗与参数紧集上一致。

## 3. 独立计算的外窗对数矩

原外窗可直接写成
\[
\chi(t)=
\begin{cases}
5-24t+36t^2-16t^3,&1/2\le t\le1,\\
-4+12t-9t^2+2t^3,&1\le t\le2,\\
0,&\text{其余}.
\end{cases}
\tag{3.1}
\]
它非负，并在非空开区间严格为正。独立逐单项式积分给
\[
M_0=\int\chi=\frac34,\qquad
M_1=\int\chi\log t=\frac34s-\frac7{16},
\]
\[
M_2=\int\chi(\log t)^2
=\frac98s-\frac34s^2-\frac{35}{96}.
\tag{3.2}
\]
其准确算法使用
\[
\int t^n(\log t)^kdt
=t^{n+1}\sum_{\ell=0}^k
\frac{(-1)^\ell k!}{(k-\ell)!(n+1)^{\ell+1}}
(\log t)^{k-\ell}
\]
并在端点 \(1/2,1,2\) 以 \(\log t=-s,0,s\) 求值。
三个预期矩已在执行前写入 `TASK_RECORD.md`，实际有理多项式
计算与它们逐项相同。

外窗的对数均值与未归一化方差为
\[
\mu_\chi=\frac{M_1}{M_0}=s-\frac7{12},\qquad
V_\chi=M_2-\frac{M_1^2}{M_0}
=2s-\frac32s^2-\frac{119}{192}.
\tag{3.3}
\]
方差也等于 \(\int\chi(t)(\log t-\mu_\chi)^2dt\)，故严格为正：
\(\log t\) 在 \(\chi>0\) 的集合上不恒定。

## 4. 混合项的唯一首项零点与能量最小值

将 (1.3)、(2.7) 放入连续配对，并用 (3.2)，得
\[
2\langle P_\xi,A_{3,\xi}\rangle_\chi^c
=2Zs^2\{b(\xi)M_0-M_1\}\frac XL+o_C(X/L).
\]
方程 \(b(\xi)=\mu_\chi\) 的唯一解就是 (1.4) 的 \(\xi_*\)，且
\(b(\xi)-\mu_\chi=2(\xi-\xi_*)\)。于是上式化为 (1.5)。
等价的展开系数是
\[
\frac{\pi^2s^2}{3}
\left[\frac32(c_S+\xi)+\frac{19}{16}-\frac{21}{8}s\right].
\]
当 \(\xi=0\) 时恢复 critical 分支的系数；它的严格正性只属于该
固定截断选择，不能扩展成所有标量重标定下的正混合障碍。

平方 (1.3)，利用其统一余项和固定紧支撑，得
\[
\frac{L^2}{X}E_\chi^c(A_{3,\xi})
=Z^2s^2\int\chi(t)(\log t-b(\xi))^2dt+o_C(1).
\]
准确均值—方差分解
\[
\int\chi(t)(\log t-b)^2dt
=V_\chi+M_0(b-\mu_\chi)^2
\]
给出 (1.6)。它同时证明 (1.7) 的固定参数极限和 (1.9) 的有界
变动参数结论，没有把未经证明的一致性藏在取下确界步骤里。

最优点的归一化首个轮廓为
\[
\frac{L A_{3,\xi_*}(Xt)}{Xt}
\longrightarrow Zs(\log t-\mu_\chi).
\tag{4.1}
\]
它的外窗均值为零而平方积分严格为正。因此标量调整可消去一个
常数方向上的聚合混合系数，不能同时消去观察位置的非恒定对数项。
这里 (4.1) 是实际完整三因子源的结果，不是抽象替代模型。

## 5. 闭整数观察与有限证书

在当前族自身，(2.5)—(2.6) 给活跃绝对源质量
\(A_{\rm abs,3}=O_C(X/L)\)，普通素数绝对源质量为 \(O_C(X)\)。
前驱对任意有限真实源的 Bernoulli 转移于是给
\[
|E_\chi^{\mathbb Z}(A_{3,\xi})-E_\chi^c(A_{3,\xi})|
\le\frac{73A_{\rm abs,3}^2}{4X^3}
=O_C(1/(XL^2)),
\tag{5.1}
\]
混合配对差为 \(O_C(1/(XL))\)。两者都远小于所声明主尺度，且
均匀于固定参数紧集。这证明全文的闭整数版本。

`certify_shifted_cutoff.py` 以准确有理多项式复算 (3.2)—(3.3)，并读取
本轮 arithmetic 证书中已支付的 \(s=\log2\)、\(Z=\zeta(2)\) 精确
区间。读取时核对输入 SHA256，复算时可通过 `--primitives` 接入本次
新生成的同一证书。没有新增对数、pi、素数或零点查询。

认证区间为
\[
V_\chi\in[
0.0458231735759218151671437867596890118885,
0.0458231735759218151671437867596890118886],
\]
\[
\xi_*+c_S\in[
0.4213408993132376248134895458851423274654,
0.4213408993132376248134895458851423274655].
\]
最小能量系数的区间见 (1.8)，且有严格简界
\(59/1000<M_*<3/50\)。所有认证区间的精确宽度小于 \(10^{-43}\)。

## 6. 未作出的推断

本篇只优化一个真实源组 \(A_{3,\xi}\) 的标量截断。整个保留联合源
F 仍可通过其它源组与它抵消；(1.7) 不是 F 或原 G 的能量下界。
它没有证明 RH、原负节点计数的固定幂节省或显式充分大起点。
它精确限制了“只调一个有界标量截断就同时消去完整三因子轮廓”
这条局部办法，同时修正对固定 \(\xi=0\) 正混合系数的过宽解释。
