# 固定模上的行列式解和一次矩

采用[主文](README.md)的范围、权与常数约定。整数 $u$ 在当前模下为单位时，$h/u$ 表示乘以 $u^{-1}$。$[z]_p$ 表示模 $p$ 的最小非负剩余。

## 1. 允许比例

记 $U_H=(\mathbb Z/H)^\times$。$S_H$ 是以下集合在模 $H$ 下的全部原像
$$
 S=\{y\bmod110:y\bmod5\in A_{y\bmod2},\ y\not\equiv10\bmod11\},
 \quad A_0=\{0,1,4\},\quad A_1=\{0,2,4\}.
$$
据[原观察器分类](../ec49/README.md)第 2 节，当 $p>H$ 为素数，$C_{11}(h,p-h)=1$ 等价于 $h/p\in S_H$，因为 $h/p$ 与 $h$ 奇偶相同，且 $9h+10(p-h)=10p-h$。比例为 $60/110=6/11$。

写 $v=b\bmod H,\ \alpha=a\bmod H$。令
$$
 \begin{aligned}
  g_v&=(v,H),\qquad
  t_v=g_v/\varphi(g_v),\qquad
  D_v=\{\alpha\bmod H:(\alpha,g_v)=1\},\\
  \mathcal L_{\alpha,v}
   &=\{(u,h)\in U_H\times\mathbb Z/H:\alpha u-vh=1\},\\
  r_v(\alpha)
   &=\frac{\#\{(u,h)\in\mathcal L_{\alpha,v}: h/u\in S_H\}}
           {|\mathcal L_{\alpha,v}|},\qquad \alpha\in D_v .
 \end{aligned}
$$
$|D_v|=H/t_v$。若 $\alpha\notin D_v$，纤维为空。否则 $u\equiv\alpha^{-1}\bmod g_v$，有 $\varphi(H)/\varphi(g_v)$ 个单位提升，每个给 $g_v$ 个 $h$，故纤维大小为 $\varphi(H)t_v$。若暂不要求第一坐标为单位，解有 $H$ 个，从任一解出发，恰由加 $k(v,\alpha)$、$k\bmod H$ 扫完，因为 $(v,\alpha,H)=1$ 使它的阶为 $H$。

对真实锚，所有整数解由一组解加 $k(b,a)$ 得到。按模 $H$ 看即为上面的平移。$ap-bh=1$ 已迫使 $(p,b)=1$，只要再要求 $(p,H)=1$ 就得到全部模 $Hb$ 的允许单位筛选。约化至模 $110b$ 时，单位群满射且每个原像大小相同，$h\bmod110$ 由 $p\bmod110b$ 决定。因此
$$
      \delta_{a,b}=\frac{r_v(\alpha)}{\varphi(b)},\qquad
      9/20\le r_v(\alpha)\le3/4 .                                  \tag{5}
$$
取更大 $H$ 不改变右侧的比例，它只取决于 $(\alpha,v)\bmod110$。这里以及下文对每个 $\alpha\in D_v$ 都可取相容约分锚，例如固定充分大的 $b\equiv v\bmod H$，用下一段的计数。也可直接对纤维作 CRT，额外素数或素幂只引入等重提升。

对固定 $b$，落到 $\alpha\in D_v$ 的锚数为
$$
        \frac{\varphi(b)}{|D_v|}+O_H(\tau(b)).                       \tag{6}
$$
这里 $\tau$ 是约数个数。按 $d\mid b,\ d\mid a$ 反演，只有 $(d,H)=1$ 的项非零，各项的计数为 $b/(dH)+O(1)$，即得。若改为固定 $v$ 并令 $u\in U_H,h\bmod H$ 独立均匀，$\alpha=(1+vh)/u$ 也在 $D_v$ 上均匀，给定 $\alpha$ 后 $(u,h)$ 在纤维内均匀。因为所有非空纤维等大。特别地，
$$
                \mathbb E_{\alpha\in D_v}r_v(\alpha)=6/11 .           \tag{7}
$$

## 2. 每枚素数的逆元

固定 $p\in I$ 为素数，$p>\max(2B,H)$。每个 $b$ 只能给一个锚
$$
        h=[-1/b]_p,\qquad a=(bh+1)/p .
$$
确有 $1\le a<b$ 且 $(a,b)=1$。在 $p\bmod H$ 和 $b\bmod H$ 固定时，$a\bmod H$ 已由 $h\bmod H$ 唯一决定。

先将 $b$ 限在 $(B,2B]$ 内任意子段、任意一个模 $H$ 的类，并允许加上 $d\mid b$，其中 $1\le d\le 2B$。若相容，$b$ 在这段上走一条公差 $[H,d]$ 的等差数列。$p$ 与该公差互素，$h\bmod H$ 每一类的次数等于数列长度的 $1/H$ 加 $O_H(\sqrt x L^2)$。这是[此前逐素数证明 (14)](../ec49/README.md)的同一 Fourier 计算。具体地，$b$ 的序列与 $h$ 在 $[1,p-1]$ 中指定类的序列都是公差与 $p$ 互素、长度不超过 $p$ 的等差数列。非归一化加性 Fourier 系数的绝对值和各为 $O(p\log p)$，双反演后每一非零频率对用 Weil 界 $2\sqrt p$，恰一个零频时模为 1。零频项与所列主项相差 $O_H(1)$。空数列可略过。

在 $\sum F\delta^j N$ 的该素数份额中，将 $h\bmod H$ 换为均匀平均。$j=0$ 由分部求和，误差 $O_H(\sqrt x L^2)$。$j=1$ 时用
$$
          \frac b{\varphi(b)}=\sum_{d\mid b}\frac{\mu^2(d)}{\varphi(d)}
$$
展开，保留 $r_v(\alpha)$ 并对 $F_{\alpha,v}(b/B)/b$ 分部求和。因 $\sum_{d\le 2B}1/\varphi(d)\ll L$，误差 $O_H(\sqrt x L^3/B)$。两式都可吸收任意固定的对数幂损失，因为 $B\ge 2\ell/L^C$。

再按 $p\bmod H$ 求和。由[短窗式 (1)](../ec49_short/README.md)及分部求和，每单位类有 $\Pi/\varphi(H)+O_{H,A}(\Pi L^{-A})$ 枚素数，$A$ 任意。因此用第 1 节的均匀性得到
$$
 \sum F\delta^j N
   =\Pi\sum_{B<b\le2B}\frac{1}{\varphi(b)^j}
     \,\mathbb E_{\alpha\in D_v}\big[F_{\alpha,v}(b/B)r_v(\alpha)^{j+1}\big]
       +O_A(\Pi B^{1-j} L^{-A}).
$$
按 (5)、(6) 主项就是 $\Pi\sum F\delta^{j+1}$ 加 $O(\Pi B^{-j+o(1)})$，即为[主文式 (2)](README.md)。其中 $F=1,\ j=0$ 时特别给
$$
             T=\sum N=(6/11)B\Pi+O_A(B\Pi L^{-A}).                    \tag{8}
$$

## 3. 允许比例平方的平均

记 $v$ 在 $\mathbb Z/H$ 上均匀，给定 $v$ 后 $\alpha$ 在 $D_v$ 上均匀，写 $\mathbb E_{v,\alpha}$ 表示这样的平均。置
$$
 \mathfrak S_H=\prod_{p\nmid H}\left(1+\frac1{p(p-1)}\right).
$$
有
$$
 \boxed{\displaystyle
 \sum F\delta^2=
       \mathfrak S_H
       \int_1^2\mathbb E_{v,\alpha}
          [t_v F_{\alpha,v}(z)r_v(\alpha)^2]\frac{dz}{z}
       +O_H(B^{-1+o(1)}).}                                             \tag{9}
$$
确实由 (5)、(6)，求和化为
$$
  \sum_{B<b\le2B}\frac1{\varphi(b)}
              \mathbb E_{\alpha\in D_v}[F_{\alpha,v}(b/B)r_v(\alpha)^2]
           +O_H(B^{-1+o(1)}).
$$
把 $b/\varphi(b)$ 写成 $t_v\sum_{d\mid b,(d,H)=1}\mu^2(d)/\varphi(d)$。固定 $d,v$ 后 $b$ 在一条模 $Hd$ 的类中，按有界变差取积分，因还有权 $1/b$，误差 $O_H(1/B)$。对 $d\le2B$ 加权求和只付 $O(L)$，再将主项中 $\sum_{(d,H)=1}\mu^2(d)/(d\varphi(d))$ 补全，余项 $O(B^{-1+o(1)})$。这就给 (9)。该式的右端将在两枚素数的联合计数中从差值一侧再次出现。
