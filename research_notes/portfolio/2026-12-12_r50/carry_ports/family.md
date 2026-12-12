# 不作平滑的截点族也可只保留对数多个口

[移动观察](moving.md)在端部用 Gamma 权。若允许对截点作**平方平均**，各个观察本身都可以使用截然分明的硬截点，并且仍只要对数多个商口。这里保留真正的计数中心及整数背景，记
$$
  f_n(m)=(c_m(n)-\alpha_n)(P(m)-1),\qquad
  G_y(n)=\sum_{y<m\le n} f_n(m).
$$
令 $a=7/90,\ b_1=1/2$。定义两种未平滑观察
$$
 U_\tau(n)=\sum_{\substack{32\le m\le n\\n/m<\tau\log m}} f_n(m)
      \quad(a\le\tau\le b_1),\qquad
 V_{\tau,N}(n)=G_{\tau N/\log N}(n)\quad(1\le\tau\le60).
$$
前者的切点随 $n$ 移动，后者在整个倍增块共用同一个切点。令
$$
 I_U(N)=\int_a^{b_1}\|U_\tau\|_N^2d\tau,\qquad
 I_V(N)=\int_1^{60}\|V_{\tau,N}\|_N^2d\tau .
$$
两者都是有限分段常数的积分，也可按跳点排序再求有限和。

**定理。** 对 $I=I_U,I_V$ 分别有
$$
       \limsup_{k\to\infty}\frac{\log(1+I(2^k))}{k\log 2}=2\Theta-1 .
                                                                    \tag{25}
$$
于是 RH 等价于其中任一平均平方能量有固定对数幂上界。RH 下两者都为 $O(\log^6(2N))$。没有假设几乎所有切点的误差可作为有符号和逐口相加。

先看上界。在两个族中，每段上 $m\gg N/\log N$。系数 $c_m(n)-\alpha_n$ 作 $m$ 的函数，变差 $O(\log N)$。和[式 (3)](moving.md)相同的分部求和，统一给出每行 $O(N^\Theta\log^3 N)$。

下界将[式 (1)](moving.md)写成未平滑行的正权平均。先在 $x\ge32$ 去掉 $w_x$ 的两处截断，取 $W_x(n/x)$。固定 $n$，考察两个参数代换
$$
       n=x\log x\cdot \tau\quad(\text{第一族}),\qquad
       x=\tau N/\log N\quad(\text{第二族}).
$$
第一族有唯一解 $x>1$，取 $\tau\in[a,b_1]$ 时
$x\asymp N/\log N$，两端的 $x$ 落在第二族允许的区间内，后者由 $\log x/\log N\to1$ 一致得到。记
$F(\tau)=W_{x(\tau)}(n/x(\tau))$，第一族取密度 $r=-F'$，第二族取 $r=F'$。两者都非负，积分不超过 1。并且一致有
$$
                        r(\tau)\ll\sqrt{\log N}.                       \tag{26}
$$
确实，两个代换下 $|x'/x|\ll1$，形状 $q=d\log x\asymp\log N$，$|q'|\ll1$，$|(n/x)'|\ll\log N$。Gamma 密度的最大值 $O(q^{-1/2})$，在 $(q-1)/6$ 代入 Stirling 公式即可。对形状的偏导由积分下求导，绝对值至多
$$
   \mathbf E\left|\log(6U_x)-\frac{\Gamma'(q)}{\Gamma(q)}\right|
   \le\sqrt{(\log\Gamma)''(q)}\ll q^{-1/2}.
$$
中间用 Gamma 密度下 $\log(6U_x)$ 的方差，求导两次可得。末项亦由 $\sum_{\ell\ge0}(q+\ell)^{-2}$。因此 (26) 成立。

对第一族，给定 $m$ 被 $U_\tau$ 纳入时 $\tau>n/(m\log m)$。在过渡段内积分 $r$ 会得到 $W_m(n/m)-F(b_1)$，低于参数下端则取全部质量，高于上端则为 0。由[截断误差](moving.md)，两端损失 $1-F(a)$ 与 $F(b_1)$ 均为 $O((N/\log N)^{-0.53})$。对第二族，给定 $m$ 的保留条件是 $\tau<m\log N/N$，相应积分得到 $W_m(n/m)-F(1)$，同样在两端按总质量截断。由于 $1,60$ 对应的 $x$ 跨过两处过渡位置，单调性给相同的端部误差。在实际 $m$ 离开过渡段后，用同一单调性比较 $W_m$ 与 0 或 1 即可。充分大 $N$ 时有限个 $m<32$ 都不在支撑内。

用 $\sum_{m\le n}|f_n(m)|\ll n$，将这些端部误差合并。对两个族分别记其成员为 $R_\tau$，得到
$$
   B(n)=\int r(\tau)R_\tau(n)\,d\tau+O(N^{0.47}\log^{0.53}N).
$$
密度可随 $n$ 变动，但总质量至多为 1，且有 (26) 的一致上界。用加权 Cauchy 不等式后对 $n$ 求和，
$$
                 \|B\|_N^2\ll \sqrt{\log N}\, I(N)+o(1).
$$
结合[式 (2)](moving.md)即得 (25)。这里没有将平方平均结论加强成任意给定的单个参数 $\tau$ 均有同一增长指数。
