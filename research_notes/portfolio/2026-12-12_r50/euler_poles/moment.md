# 角指标和高度联合平均的移位二次矩

## 1. 对象、可变窗口与结论

继续用[筛权](weights.md)的记号。$F=\mathbf Q(\sqrt{-3})$，$\mathcal O=\mathbf Z[\omega]$，$\omega=e^{2\pi i/3}$，$\xi((z))=\overline{z/|z|}^{\,6}$。理想与固定有限导子 $\mathfrak f$ 互素。$j$ 取一个固定剩余类 $j\bmod m$，$m\ge1$ 固定。在本节 $\nu$ 是固定的本原有限特征。写
$$
 \chi_j=\xi^j\nu,\qquad L_j(s)=L(s,\chi_j),\qquad
 h_j(s)=A^s\Gamma(s+3j),\qquad A=\frac{\sqrt{3N\mathfrak f}}{2\pi}.
$$
只用[同轮 Hecke 输入](../euler_boundary/hecke.md)的全纯性、函数方程
$h_j(s)L_j(s)=\varepsilon_j h_j(1-s)L(1-s,\bar\chi_j)$、$|\varepsilon_j|=1$ 和固定带上的多项式界。$j$ 为正，此时没有极点。

$B$ 为角指标尺度，$L=\log B$。定义
$$
       \mathcal M_j(t)=\sum_{d}\lambda_d\chi_j(d)n_d^{-1/2-it},
       \qquad \theta=99/100,\qquad Y=B^\theta.
$$
取 $J=[t_0,t_0+w]$ 在固定紧区间中，$w\ge B^{-1/300}$。取常数 $0<u<v$。平均区域为
$$
       u B\le j\le v B,\qquad t\in I_j=(6j+c_0)J,
                       \qquad c_0\in\{1,2\}.
$$
令 $\mathcal V_B=\sum_j |I_j|\asymp B^2w$，其中始终只取指定剩余类。记 $\mathbb E_B$ 为在此区域按 $\sum_j\int_{I_j}dt$ 积分并除以 $\mathcal V_B$。则一致有
$$
\boxed{
 \begin{aligned}
   &\mathbb E_B\left[
    L_j(1/2+a/L+it)L(1/2+c/L-it,\bar\chi_j)
                                  |\mathcal M_j(t)|^2\right]
                      =\mathcal I(a,c)+o(1),\\
   &\mathcal I(a,c)=\frac{1+e^{-2(a+c)}}{2}
       +\frac{1-e^{-2(a+c)}}{\theta(a+c)}
                                   (U+\theta^2 ac V).
 \end{aligned}}                                                            \tag{5}
$$
$a,c$ 可为固定紧集内的复数，$U,V$ 是式 (3) 中的积分。$a+c=0$ 取连续值。允许对 $a,c$ 任意固定阶求导。

先按光滑权
$$
         \Psi(j/B,(t/(6j+c_0)-t_0)/w)
$$
证明，$\Psi$ 为固定光滑紧支撑函数，第一坐标在正实轴。主项用相应的加权体积。所有余项都为 $o(B^2 w)$，对所列窗口一致。锐截断放在最后处理。

## 2. 两段求和公式

设 $\alpha=a/L,\ \beta=c/L$，$s=1/2+\alpha+it,\ s'=1/2+\beta-it$。置
$$
\begin{aligned}
 V_{\alpha,\beta}(n)
    &=\frac1{2\pi i}\int_{(2)} e^{z^2}
      \frac{h_j(s+z)h_j(s'+z)}{h_j(s)h_j(s')}\, n^{-z}\frac{dz}z,\\
 X_{\alpha,\beta}
    &=\frac{h_j(1-s')h_j(1-s)}{h_j(s)h_j(s')}.
\end{aligned}
$$
将两完备函数乘积放进第一个积分，再除去未移位的 $h_j(s)h_j(s')$。移线到 $-2$，取 $z=0$ 留数，余项换 $z\mapsto-z$ 并用函数方程。两根数相消，得
$$
\begin{split}
 L_j(s)L(s',\bar\chi_j)
 &=\sum_{k,l}\frac{\chi_j(k)\bar\chi_j(l)}{n_k^s n_l^{s'}}
                           V_{\alpha,\beta}(n_k n_l)\\
 &\quad+X_{\alpha,\beta}\sum_{k,l}
      \frac{\chi_j(k)\bar\chi_j(l)}{n_k^{1-s'}n_l^{1-s}}
                           V_{-\beta,-\alpha}(n_k n_l).
\end{split}                                                               \tag{6}
$$
所有 $V,X$ 还依赖 $j,t$。当 $j\asymp B,\ |t|\ll B$ 时，
$$
 X_{\alpha,\beta}= e^{-2(a+c)}(1+O(1/L)).
$$
把 $j$ 在这些光滑核中连续化，对每个固定 $r,k,H$，有
$$
 \begin{aligned}
 \partial_j^r\partial_t^k X_{\alpha,\beta}&\ll B^{-r-k},\\
 \partial_j^r\partial_t^k V_{\alpha,\beta}(n)
           &\ll_{r,k,H} B^{-r-k}(1+n/B^2)^{-H}.
 \end{aligned}                                                            \tag{7}
$$
具体地，在每条固定 $\Re z=\sigma$ 上，$|\Im z|\le B^{1/4}$ 时 Stirling 公式使 Gamma 商及其导数在除去 $B^{2\sigma-r-k}$ 后至多为 $1+|\Im z|$ 的固定幂。两项虚部互反到有界微扰，主对数中无随 $\Im z$ 增长的实指数项。也可用对数导数的差为 $O((1+|z|)/B)$ 及高阶导数的相应差界。更大的 $|\Im z|$ 仍用 Stirling。具体地，当 $\Re u\gg B$ 时 $|\Im(\Gamma'/\Gamma)(u)|\ll1$，沿虚向平移的对数模改变量至多 $O(|\Im z|)$。包括固定阶导数在内，商至多付 $B^{O(1)}(1+|\Im z|)^{O(1)}e^{C|\Im z|}$，可由 $e^{z^2}$ 吸收。对 $n\le B^2$ 移线至 $-1/8$ 并取常数留数，$n>B^2$ 移至 $H$，即得 (7)。同理导出 $X$ 的展开及导数界。

## 3. 非对角为何可略

取 $0<\epsilon<1/10000$ 固定。由 (7)，截至 $n_k n_l\le B^{2+\epsilon}$，尾部可任意幂小。乘上 $|\mathcal M_j(t)|^2$，记外侧两个理想为 $d,e$，置
$$
                   K=kd,\qquad K'=le.
$$
乘性使震荡部分只有
$$
       \xi(K/K')^j\, (n_K/n_{K'})^{-it}
$$
及固定的模一有限特征。加权核按 $j,t$ 每一次微分只付 $O((Bw)^{-1})$，由 (7) 和 $\Psi$ 的形式直接得到。对 $t$ 分部积分，对固定等差数列上的 $j$ 逐次差分，除非
$$
       |\log(n_K/n_{K'})|\ll B^\epsilon/(Bw),\qquad
       |\xi(K/K')^m-1|\ll B^\epsilon/(Bw),                                \tag{8}
$$
积分与求和可任意幂小。每次差分只在有界个平移支撑并集上估计，其 $\sum_j\int dt$ 体积仍为 $O(B^2 w)$。截断内各标签数及系数和均至多为 $B$ 的固定幂，故可先选足够多的分部积分次数。

在 (8) 内令 $n_K,n_{K'}\asymp N$。有
$$
                 N\ll B^{1+\theta+\epsilon/2}.
$$
取生成元 $z,z'$。对某个 $6m$ 次单位根 $\zeta$，
$$
    |z'-\zeta z|\ll \sqrt N B^\epsilon/(Bw)\ll B^{-1/1000}.                \tag{9}
$$
最后用 $w\ge B^{-1/300}$，指数至多
$-(1-\theta)/2+1/300+5\epsilon/4<-1/1000$。若 $\zeta\in F$，则它是六次单位，(9) 迫使 $K=K'$。还须处理其他旋转，因为只取了角指标的一个等差数列。

若 $\zeta\notin F$，乘 $\zeta$ 在基 $1,\omega$ 上的实矩阵有一个实代数无理系数 $\lambda$。对于某个固定 $D\ge1$，
$$
               \|h\lambda\|_{\mathbf R/\mathbf Z}\gg |h|^{-D}
                                \qquad(0\ne h\in\mathbf Z).
$$
将 $\lambda$ 的最小整系数多项式代入最接近的有理数并用中值定理即可。任一非零 $\zeta z-z'$ 的模也至少为 $c(1+\sqrt N)^{-D'}$，因为它是固定数域中的代数整数，其余嵌入下模为 $O(1+\sqrt N)$。当 $\zeta\notin F$ 时等于零不可能。故 $N\le B^\delta$ 的情形可由取充分小的固定 $\delta>0$ 整体排除。

对 $N>B^\delta$，固定 $z$ 两个整数坐标中不对应 $\lambda$ 的一个。余下坐标在长度 $O(\sqrt N)$ 的区间内，(9) 要求它乘 $\lambda$ 后加某个固定实数，距整数 $O(B^{-1/1000})$。每段 $B^{1/(2000D)}$ 个连续整数至多有一个满足，因为两个不同解相减违反前述下界。$z$ 给定后至多一个 $z'$。故所有满足 (9) 的非对角对在这一层至多
$$
              O_m(N B^{-1/(2000D)}+\sqrt N)
                        \ll_m N B^{-\delta'}
$$
个，$\delta'>0$。每一对的 $d,e$ 分解数及其权 $|\lambda_d\lambda_e|$ 只付 $B^{o(1)}$，原分母模的倒数为 $O(1/N)$，因为移位实部是 $O(1/L)$。连同 $O(\log B)$ 层及外部体积，非对角均为 $o(B^2 w)$。

## 4. 两个留数

现在 $K=K'$。令 $g=(d,e),\ d'=d/g,\ e'=e/g$，则 $k=e' h,\ l=d'h$。可先把先前的 $n_k n_l$ 截断补回，仍由 (7) 可行。对角项第一段在
$\lambda_d\lambda_e n_{e'}^{-\alpha}n_{d'}^{-\beta}/n_{[d,e]}$
之外，为
$$
  \frac1{2\pi i}\int_{(2)}
       e^{z^2}\frac{h_j(s+z)h_j(s'+z)}{h_j(s)h_j(s')}
           (n_{d'}n_{e'})^{-z}
           \zeta_{\mathfrak f}(1+\alpha+\beta+2z)\frac{dz}{z}.
$$
第二段将 $(\alpha,\beta)$ 换成 $(-\beta,-\alpha)$，并乘 $X_{\alpha,\beta}$。先设 $|a+c|$ 有固定正下界，积分线移至 $-1/8$。

- 新直线的误差，对 $d,e$ 求和后为 $O(B^{-(1-\theta)/4+o(1)})$。确有 $(n_{d'}n_{e'}/B^2)^{1/8}\ll B^{-(1-\theta)/4}$，且
$\sum_{d,e}|\lambda_d\lambda_e|/n_{[d,e]}\ll B^{o(1)}$，后者按 $n_{[d,e]}\le Y^2$ 的标签分组用除数界。$\zeta_{\mathfrak f}$ 的多项式界见[筛权第 1 节](weights.md)。
- 两段中 $\zeta_{\mathfrak f}$ 极点位于 $z=\mp(\alpha+\beta)/2$，留数逐对抵消。两处的 $e^{z^2}$ 相同，乘 $X_{\alpha,\beta}$ 后 Gamma 分子、分母对应相同，范数移位都是 $n_{e'}^{(\beta-\alpha)/2} n_{d'}^{(\alpha-\beta)/2}$，$1/z$ 符号相反。
- $z=0$ 的留数给出
$$
  \zeta_{\mathfrak f}(1+\alpha+\beta)D_B(a,c)
      + X_{\alpha,\beta}
           \zeta_{\mathfrak f}(1-\alpha-\beta)D_B(-c,-a).
$$
由[筛权式 (3)](weights.md)，$X_{\alpha,\beta}$ 可换成 $e^{-2(a+c)}$，总误差 $o(1)$。两个主极点系数分别为 $\pm\kappa_{\mathfrak f} L/(a+c)$，乘回对角和即得 (5) 所示 $\mathcal I(a,c)$。

单个 $j,t$ 上的上述对角误差一致为 $o(1)$。光滑权求和积分后得 (5) 的光滑版本。在 $a+c=0$ 两边解析延拓，固定 $a$ 对 $c$ 取包围给定紧集、且 $|a+c|$ 有统一正下界的圆，用最大模原理消除限制。

## 5. 锐窗口

对 $c=\bar a$，被积函数非负。用固定光滑上下权夹住 $(j/B,(t/(6j+c_0)-t_0)/w)$ 平面上的矩形 $[u,v]\times[0,1]$。上下权相差的加权体积可任取小于 $\epsilon' B^2 w$，因为更换第二坐标的 Jacobian 是 $(6j+c_0)w$，角指标在固定剩余类上作 Riemann 求和。先固定上下权让 $B$ 趋于无穷，最后令 $\epsilon'\downarrow0$。对一般 $a,c$，在边带用两次非负情形与 Cauchy。所得 $o(1)$ 在紧集及相应窗口族上一致。两变量的 Cauchy 积分公式允许任意固定阶求导。
