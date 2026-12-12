# 定常对称链的全参数逆条件数

对[原六轴路由](../h5_markov/README.md)，令 $t=(1+\rho)/2$，记次数律和 $k$ 分量终端律为 $p_t,P_t$，$s=nt$。固定 $1\le k\le5$。用[前稿](../h5_markov/scores.md)的 $B,\gamma$，记 $C_k=\int |B|\gamma/2>0$，$\varphi$ 是标准一维 Gaussian 密度。则
$$
 \boxed{\qquad
 \sup_{0\le t<t'\le1}
       \frac{\mathrm{TV}(p_{t'},p_t)}{\mathrm{TV}(P_{t'},P_t)}
          \ \sim\ \frac{\varphi(1)}{6 C_k}\,\frac{n^3}{\log n}.
 \qquad}                                                             \tag{1}
$$
对数为自然对数。参数可随 $n$ 变化，两端点都包括。只要 $n\ge2$，不同参数已经有不同终端分布，由[游程方差严格递增](runs.md)和[有限步六阶均值](../h5_markov/scores.md)即知。

## 1　全区间终端 TV 的统一下界

写 $V=\mathbb E S^2$，$\Delta V=V(t')-V(t)>0$。证明
$$
                \mathrm{TV}(P_{t'},P_t)
                      \ge(C_k-o(1))\,\Delta V/n^3 .                   \tag{2}
$$
这里对不同参数不设最小间距。为此仅用终端样本的有界函数，允许不看次数余类。令 $\zeta$ 为光滑紧支撑函数，$|\zeta|\le1$，测试标准化坐标 $x=(H_1,\ldots,H_k)/\sqrt n$。记 $\mathbb E_u$ 为符号和等概率取 $\pm u$ 时的条件平均，$u\in[0,n]$ 是与 $n$ 同奇偶的整数。零处只取零。

对任意 $u'>u$，一致有
$$
     \mathbb E_{u'}\zeta-\mathbb E_u\zeta
        =\frac{u'^2-u^2}{n^3}\left(\int\zeta B\gamma+o_\zeta(1)\right).
                                                                        \tag{3}
$$
确实在频率 $v$ 处，由[前稿的轴包公式](../h5_markov/local.md)，零点邻域内条件特征函数为
$$
      e^{nL(v/\sqrt n)}
           \cos\{u\phi(v/\sqrt n)\},\qquad
      \phi(z)=-iD(z)=-\kappa(z)/6+O(|z|^5).
$$
对余弦关于 $u^2$ 作除差，在零点按连续值取导数。绝对值至多 $\phi^2/2$。对固定 $v$ 有 $|u\phi(v/\sqrt n)|=O(n^{-1/2})$，所以该除差乘 $n^3$ 一致趋于 $-\kappa(v)^2/72$。在 $|v|\le c\sqrt n$ 的小区中乘轴包模后，受 $C |v|^6 e^{-c'|v|^2}$ 控制。更远处两特征函数绝对值均至多一，分母至少四，而 $\zeta$ 的 Fourier 变换有任意阶多项式衰减，付 $n^3$ 后的积分仍趋零。取逆变换给出 (3)，该论证保留了格点分布中可能存在的高频信息，仅为下界选取特定测试。

[游程随机序](runs.md)给出 $u'\ge u$ 的耦合，故平均 (3) 时所有权重 $u'^2-u^2$ 非负，和为 $\Delta V$。对测试误差取上界无需再付独立于参数差的余项。最后让 $\zeta$ 在 $|B|\gamma$ 积分意义下逼近 $B$ 的符号，例如取 $B/\sqrt{B^2+\epsilon^2}$ 乘递增的光滑紧截断。由 TV 对偶即得 (2)。

## 2　按左端点分区的上界

设 $s'=nt'$。固定 $0<\epsilon<1$。

**若 $s\ge(6-\epsilon)\log n$。** 按[游程式 (5)、(6)](runs.md)，在
$(6-\epsilon)\log n\le w\le K\log n$
有 $\|\dot p\|_{\rm TV}\le(\varphi(1)+o(1))\dot V/w$，在更大 $w$ 用 $C\dot V/w$。提前固定足够大的 $K$ 使 $C/K<\varphi(1)/6$。从 $s$ 到 $s'$ 积分得
$$
    \mathrm{TV}(p_{t'},p_t)
              \le \frac{\varphi(1)+o(1)}{(6-\epsilon)\log n}\Delta V.
$$
与 (2) 配合即给出所需上界，末尾可令 $\epsilon\downarrow0$。

**若 $s<(6-\epsilon)\log n$。** 若 $\Delta V\ge K_1\log n$，直接用输入 TV 不超过一与 (2)。选择固定 $K_1>6/\varphi(1)$ 即足够。余下假定 $\Delta V<K_1\log n$。此时由[方差公式](runs.md)知 $s'\le K_2\log n$，其中 $K_2$ 固定。理由是 $s\le6\log n$ 时 $V=O(\log n)$，由单调性 $t'$ 不可能达到 $1/2$，而 $t'\le1/2$ 时 $V(t')\ge nt'$。

记 $s_0=(6-\epsilon/2)\log n$。如果 $s'\le s_0$，沿整段积分[余类导数界 (2)](boundary.md) 得
$$
       \mathrm{TV}(P_{t'},P_t)
         \ge c\, e^{-s_0/2}\Delta V
         =c\,n^{-3+\epsilon/4}\Delta V .
$$
由[输入粗界 (3)](runs.md)，比值为 $o(n^3/\log n)$。若 $s'>s_0$，仍可用同一余类信号的单调性，只积分 $[s_0-1,s_0]$，该段在 $[s,s']$ 内且 $\dot V=1+o(1)$。因此终端 TV 至少为 $c' n^{-3+\epsilon/4}$。再用输入 TV 不超过一，所得比值仍为 $o(n^3/\log n)$。以上论证没有忽略任一端点的极小参数差。

## 3　匹配的参数对

取
$$
              s=6\log n+\log\log n,\qquad s'=s+1 .
$$
由[游程式 (6)、(8)](runs.md) 有 $\Delta V\to1$，输入 TV 渐近于 $\varphi(1)/(6\log n)$。同时[临界局部式 (3)](boundary.md)中的余类项已趋零，终端 TV 渐近于 $C_k/n^3$。两式相除即得 (1)。因此最坏损失相对于固定内部参数区间的 $n^2$ 又多出一个 $n/\log n$ 因子。它来自接近交替符号的序列，且必须定量控制余类信息开始衰减的尺度。
