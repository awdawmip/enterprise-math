# 没有近整数例外的最长初段

记 $G=10^{1050}$，$r,s,v$ 分别为 [parameters.json](parameters.json) 中 `parameters.rho`、`parameters.c`、`parameters.d` 的第一个整数。以下把
$$
 \mathcal B=G^{-1}([r,r+1]\times[s,s+1]\times[v,v+1])
$$
看成独立闭盒。上一步已证所求真值 $(\rho,c,d)$ 落在其中。本节先证对整个盒的一致算术结论，再用解析前提转回真值。令
$$
 f(m)=\rho m+c+d/m,\qquad E=400000.
$$
称 $m\ge10^8$ 为近点，若有整数 $j$ 满足 $m^2|f(m)-j|\le E$。取 $M$ 为 [window.json](window.json) 的 `first_unresolved[1]`，约 $1.552887586801717\times10^{525}$。则

1. 所有盒内参数、所有 $10^8\le m<M$ 均无近点。到 $m=M$ 时，盒内有参数使 $f(M)$ 为整数，另有参数使其严格在该整数两侧且各自离开近点带。
2. 在初段 $10^8\le m<M$，对每个盒内参数，$m^2|f(m)-j|$ 关于 $(m,j)$ 的唯一极小位置都是 $(416117936,8921583927)$。最小值落在 $(18097993.37,18097993.38)$。
3. 在 [1107 的符号定理](../../../portable_direct/2026-11-26_r6_prefix1107_signed_density_jet.md) 及 [1097 的无限后缀单调性](../../../portable_direct/2026-11-26_r6_prefix1097_effective_monotone_last_negative.md) 下，真参数的全局末负整数满足
$$
   \boxed{\quad K_{\rm last}(m)=
      \left\lfloor \frac{r m^2+s m+v}{Gm}\right\rfloor
       \quad(10^8\le m<M).\quad}
$$
这是逐点同时成立的公式，继承 $D_m(k)=D(m+8,k)=\mathcal L[x^m(1-x)^k]$ 的记号。未逐行生成原生值。$M$ 是这个盒单独能保证的初段右开端点。没有断言真值在 $M$ 碰到整数或使任何原生读数为零。

## 一个窗只枚举几个整截距

[window.py](window.py) 采用 [1116 的连分数直线](../../../portable_direct/2026-11-27_r6_prefix1116_convergent_lattice.md) 并按大于近点域的区域做极值核验。分窗 $L\le m\le H=2L-1$，从 $L=10^8$ 开始逐次加倍。末尾设保护上限 $32\cdot10^{525}$，实际在到达上限之前找到 $M$。取 $r/G$ 的收敛分数中最后一个 $q\le L$ 的 $p/q$，只需它既约，近似度好只影响成本。

暂取粗带 $m|f(m)-j|\le1$。因 $E<m$，每个近点都在带内。令
$$
            h=qj-pm,\qquad a=qr-pG,\qquad b=a+q.
$$
若某一盒内参数使命中粗带，必有
$$
 \frac{\min(aL,aH)+qs+q(v-G)/H}G
       \le h \le
 \frac{\max(bL,bH)+q(s+1)+q(v+1+G)/L}G.
$$
确实，展开 $h=(q\rho-p)m+qc+q(d+m(j-f))/m$，利用 $d>9$ 分项取界即可。取整后逐个 $h$ 解 $pm\equiv-h\bmod q$，列出窗中该剩余类的所有 $m$，相应 $j=(pm+h)/q$。

此时每一对 $(m,j)$ 的真实盒像恰为
$$
 Gm(f(m)-j)\in[\ell,u],\qquad
 \ell=(rm+s-Gj)m+v,\qquad u=\ell+m^2+m+1 .
$$
因为三个坐标系数为正，沿主对角线即可取遍区间。记 $\Delta=\max(0,\ell,-u)$。先筛 $\Delta\le G$，再判 $m\Delta\le EG$，都是盒内存在性的充要条件。因此最早近点无漏无增。窗列表共有 1719 条，整截距共 5822 个，每窗至多 8 个。实际检查 19382 对 $(m,j)$，每窗至多 1148 对。2350 对通过第一层检查，这里的计数包含整个末窗。

## 尖锐性与极值

数据行顺序为 $(m\Delta,m,j,\ell,u)$，`weighted_minimum` 的第一项改为 $\Delta$。在首个不再排除的点 $M$，$\ell<0<u$，且
$$
    -MG<\ell<-EG/M,\qquad EG/M<u<MG .
$$
所以两个对角顶点给出相差一的下取整，沿对角线走比例 $-\ell/(u-\ell)$ 使 $f(M)=j$。

保留粗带中 $m<M$ 的行按第一项排序。`squared_minimum_and_runner` 给出前两行，第二行的 $m=134481606$，$m\Delta/G>44680897$。第一行的 $m\max(|\ell|,|u|)/G$ 仍小于该值，也小于 $10^8$。粗带外 $m^2|f(m)-j|>m\ge10^8$，故首行对每个参数都唯一最小。相同筛法给出的整个盒上 $m|f(m)-j|$ 的最小值约 $0.0002079737120571003$，位置约 $4.783491753620984\times10^{103}$，它与前一个极小位置不同。

由第一条，初段每一 $f(m)$ 的全盒区间不含整数，下取整可取左端点。真值的下取整及其后继都与 $f(m)$ 相距严格大于 $E/m^2$ 且小于一。1107 给出两个严格相反的符号。又 $\rho>21,\ c>99,\ d>9$，下取整已在 1097 的 $k\ge21m$ 锥内，正的后继之后无负值。故第三条成立。

[1126 第 3 节](../../../portable_direct/2026-11-27_r6_prefix1126_anchor_recovery_joint_certificate.md) 当时的右端点约 $4.7248\times10^{43}$。此处从 $10^8$ 重扫，先前的有限初段和旧锚误差均未作为排除输入。
