# 筛权和带移位的对角和

本节和[二次矩](moment.md)、[临界线计数](critical.md)只讨论 Hecke 函数。设 $F=\mathbf Q(\sqrt{-3})$，只取非零整理想。固定有限阶本原特征 $\nu$，有限导子 $\mathfrak f$。在本节的乘积、求和里，除明确说明外，理想均与 $\mathfrak f$ 互素。写 $n_d=Nd$，$\varphi$ 是理想 Euler 函数，$\mu$ 是理想 Möbius 函数。用
$$
      \zeta_{\mathfrak f}(s)=\sum_d n_d^{-s},\qquad
      \kappa_{\mathfrak f}=\mathop{\rm Res}_{s=1}\zeta_{\mathfrak f}(s)>0.
$$
六次单位与类数一给出按范数计数的格点公式，删去有限个素理想用容斥，故
$\sum_{n_d\le X}1=\kappa_{\mathfrak f}X+O_{\mathfrak f}(\sqrt X)$。由分部求和，$\zeta_{\mathfrak f}$ 在 $\Re s>1/2$ 除主极点外解析，离开极点在每个 $\Re s\ge1/2+\epsilon$ 上有多项式界。

## 1. 构造

令 $B\to\infty,\ L=\log B,\ \theta=99/100,\ Y=B^\theta$。置
$$
 P(x)=\frac{43x+7x^3}{50},\quad f=P',\quad x_g=\frac{\log(Y/n_g)}{\log Y},
 \qquad \mathcal G=\sum_{n_g\le Y}\frac{\mu^2(g)}{\varphi(g)} f(x_g).
$$
权支撑于 $n_d\le Y$ 的平方自由理想，定义
$$
       \lambda_d=\frac{n_d}{\mathcal G}
                \sum_{\substack{d\mid g\\ n_g\le Y}}
                \frac{\mu(g/d)\mu(g)}{\varphi(g)} f(x_g).                 \tag{1}
$$
有 $\lambda_1=1$，且
$|\lambda_d|\le \tfrac32 n_d/\varphi(d)\le\tfrac32\tau(d)$，这里 $\tau(d)$ 为除数个数。事实上 $43/50\le f\le64/50$，令 $g=dh$，忽略 $(d,h)=1$ 即得。又
$$
  \sum_{n_g\le U}\frac{\mu^2(g)}{\varphi(g)}
          =\kappa_{\mathfrak f}\log U+O_{\mathfrak f}(1),\qquad
  \mathcal G\sim\kappa_{\mathfrak f}\theta L .                              \tag{2}
$$
第一式把对应 Dirichlet 级数除以 $\zeta_{\mathfrak f}(1+s)$，每个素理想的局部商为
$(1+n_p^{-s}/(n_p-1))(1-n_p^{-1-s})$，局部一次、二次系数均为 $O(n_p^{-2})$，在 $\Re s>-1/2$ 绝对收敛，$s=0$ 时积为 1。用上述格点计数卷积即得。第二式再用 $\int_0^1 f=1$。

## 2. 归一化移位

对有界复数 $a,c$，写 $\alpha=a/L,\ \beta=c/L$。若 $g=(d,e)$，写 $d'=d/g,\ e'=e/g$，$[d,e]$ 是最小公倍数。定义
$$
 D_B(a,c)=\sum_{d,e}\frac{\lambda_d\lambda_e}{n_{[d,e]}}
                     n_{e'}^{-\alpha} n_{d'}^{-\beta}.
$$
则在 $a,c$ 的任意固定紧集上，
$$
 \boxed{\displaystyle
 \kappa_{\mathfrak f}\theta L D_B(a,c)
   =U+\tfrac{\theta}2(a+c)+\theta^2 ac V+o(1),\qquad
 U=\int_0^1 (P')^2,\quad V=\int_0^1P^2 .}                                \tag{3}
$$

设 $\varphi_s(g)=\sum_{k\mid g}\mu(g/k)n_k^s$。由 $n_{(d,e)}^{1+\alpha+\beta}$ 的除数展开，
$$
    D_B(a,c)=\sum_g\varphi_{1+\alpha+\beta}(g)y_g(a)y_g(c),\qquad
    y_g(a)=\sum_{g\mid d}\lambda_d n_d^{-1-\alpha}.
$$
此处仅平方自由 $n_g\le Y$ 的标签非零。按 (1) 换序，把最外层的倍数写为 $gh$，得到
$$
 y_g(a)=\frac{\mu(g)n_g^{-\alpha}}{\varphi(g)\mathcal G}
     \sum_{\substack{n_h\le Y/n_g\\(g,h)=1}}
         \frac{\mu^2(h)}{\varphi(h)}
          \prod_{p\mid h}(1-n_p^{-\alpha})
              f\left(x_g-\frac{\log n_h}{\theta L}\right).                 \tag{4}
$$
具体地，$d=gk,\ k\mid h$ 时符号 $\mu(gh)\mu(h/k)=\mu(g)\mu(k)$，故和出该乘积。

## 3. 式 (4) 的一致极限

所需的素理想分布估计只有
$$
         \sum_{n_p\le X}\frac{\log n_p}{n_p}=\log X+O_{\mathfrak f}(1),
$$
其中 $p$ 遍历素理想。这可由[同轮 Hecke 证明式 (6)](../euler_boundary/hecke.md)的主特征情形及分部求和得到，固定删集不影响结论。记 $\delta_x$ 是点质量。对任意固定 $T>0$，在 $[0,T]$ 上，复测度
$$
  \sum_{p}\frac{1-n_p^{-a/L}}{n_p-1}\,\delta_{(\log n_p)/L}
               \quad\longrightarrow\quad
             d\mu_a(t)=\frac{1-e^{-at}}t\,dt
$$
弱收敛。理由是先对权 $(\log n_p)/(L n_p)$ 使用上式，再乘连续函数 $(1-e^{-at})/t$，分母从 $n_p$ 换至 $n_p-1$ 的代价 $O_T(1/L)$。在 $a$ 的固定紧集上一致，且绝对值测度由常数倍的 $(\log n_p)/(L n_p)$ 测度控制。去掉所有 $p\mid g$ 仍然一致，因为
$$
  \sum_{p\mid g}\frac{\log n_p}{L n_p}=o(1)
                     \quad (n_g\le Y).
$$
确以 $n_p=\sqrt L$ 分开，两段分别为 $O(\log L/L)$ 与 $O(L^{-1/2})$。

把允许的素理想一次或零次选入的乘积测度按 $\log n_h/L$ 的加法展开。在 $[0,T]$ 上其极限为
$$
                 \delta_0+\sum_{k\ge1}\frac{\mu_a^{*k}}{k!}.
$$
固定 $k$ 时，允许重复选取造成的总变差误差为 $o(1)$，因为单个素理想的最大绝对权是 $O_T(1/L)$，绝对权之和有界。截去 $k$ 很大的部分由指数级数尾统一控制。去掉 $h=1$ 的点质量后，任意变动端点截断也一致有效，具体可用上述正测度的卷积级数支配，它的非原点部分趋于无原子测度，再用有限网格夹住端点。这个论证也适用于同时变动的 $x_g$ 与固定紧集内的 $a$。

在整个半轴上把右侧的和取 Laplace 变换。对充分大的实数 $s$，其值为
$$
 \exp\left(\int_0^\infty e^{-st}\frac{1-e^{-at}}{t}\,dt\right)
                  =\frac{s+a}{s}.
$$
绝对收敛可用 $|\mu_a|$ 的变换保证，积分等式由对 $a$ 求导得到。因此该和就是 $\delta_0+a\,dt$。这里的唯一性也可先乘固定指数衰减，再取 $x=e^{-t}$ 用多项式在 $[0,1]$ 上的稠密性。故 (4) 中的和为
$$
        f(x_g)+a\int_0^{\theta x_g} f(x_g-t/\theta)\,dt+o(1)
                    =P'(x_g)+a\theta P(x_g)+o(1).
$$
同样的 $\sum_{p\mid g}\log n_p/(L n_p)=o(1)$ 给
$\varphi_{1+\alpha+\beta}(g)n_g^{-\alpha-\beta}/\varphi(g)=1+o(1)$。带回 (2)、(4)，用 $\int_0^1 P'P=1/2$，即得 (3)。
