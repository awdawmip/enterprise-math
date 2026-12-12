# 零点计数的连续主项和局部极限

固定有限阶 $\eta$、删去集 $S$，记 $\eta$ 的像为 $\mu_m$，$\theta_\nu=\arg\nu$。以实数 $X\to\infty$ 标记左边界，写
$$
 L=\log X,\quad \delta=\frac1{6 X^{1/3}L},\quad
 N_X(J)=\sum_{\substack{1/3+\delta<\Re x<5/13\\\Im x\in J}}
                       (\operatorname{ord}_x H_\eta)_+ .
$$
计数按重数、任意高度区间端点约定。定义有界的实函数
$$
 F_X(t)=\frac{3}{\pi m}\sum_{\nu\in\mu_m}
  \int_{1/X}^1
  \mathbf1_{\{\cos(\theta_\nu-t\log(Xy))>
                 y^{1/3}(1+\log y/L)\}}\,dy .
$$
**定理 1**　存在 $c>0$，对每个固定 $A>0$，所有长度至多 $A$、中心 $|t_*|\le e^{c\sqrt L}$ 的区间一致有
$$
 N_X(J)= X\int_J F_X(t)\,dt +O_{A,\eta,S}(X e^{-c\sqrt L}).          \tag{8}
$$
右边有时小于误差。对此见 [主特征的转折和另一尺度](edge.md)。

## 局部方程的六个分支

沿用 [局部分解](divisor.md)，令 $s=\Re x-1/3$，$t=\Im x$。若 $X_p(x)=0$ 且 $s>\delta$，则
$$
 1-Q^{-6\delta}<1-Q^{-6s}\le (1-Q^{-1})Q^{-1/3-s}.
$$
由 $-\log(1-u)=u+O(u^2)$，大 $Q$ 必须满足
$(Q/X)^{1/3}(\log Q/L)\le 1+O(Q^{-1/3})$，故只需 $Q\le2X$。对任一给定 $p$，由 $z=\eta(p)\bar\alpha Q^{1/3-x}$ 的六次方程知，长度至多 $A$ 的高度窗内至多 $O_A(1+\log Q)$ 个局部根。

在 $Q$ 足够大时，$\epsilon=(1-Q^{-1})Q^{-1/3}$ 小。方程 $1-z^6-\epsilon\alpha z=0$ 的根可按 $\omega^6=1$ 编号。令 $\phi=\arg(\alpha\omega)$。在 $z/\omega=1$ 处对参量 $\epsilon\alpha\omega$ 用隐函数定理，得到对全部相位一致的
$$
 z_\omega=\omega(1-\epsilon e^{i\phi}/6+O(\epsilon^2)).
$$
每根产生一列高度，列内的实部相同。具体为
$$
 6Q^{1/3}s\log Q=\cos\phi+O(Q^{-1/3}),\qquad
 t\log Q\equiv\theta_{\eta(p)}-\phi+O(Q^{-1/3})\pmod {2\pi}.          \tag{9}
$$
故上限 $s<5/13-1/3$ 自动满足。下限 $s>\delta$ 的判别与
$$
 \cos\phi>r_X(y),\qquad
 y=Q/X,\quad r_X(y)=y^{1/3}(1+\log y/L)
$$
只可能在 $|\cos\phi-r_X(y)|\ll Q^{-1/3}$ 时不同。局部根的位置误差与列的整数编号无关。

## 从角扇形到有端点的高度窗

先计所有局部根，以后扣除可能抵消。取小常数 $a>0$，记 $E=e^{a\sqrt L}$，暂容许 $|t_*|\le E$。舍弃 $Q<X/E$ 至多损失 $O_A(XL/E)$，仅用每个范数至多两个素理想即够。主项中 $y<1/E$ 之段也至多 $O_A(X/E)$。

对 $1/E\le y\le2$，以长度至多 $E^{-6}$、个数 $O(E^6)$ 的相邻小区间分割。给定 $\nu$ 和一段中的参考点 $y_0$，冻结该段上的两个条件为
$$
 \cos\phi>r_X(y_0),\qquad
 \theta_\nu-\phi+2\pi k\in J\log(Xy_0),\quad k\in\mathbf Z .          \tag{10}
$$
角按 $[0,2\pi)$ 表示。可用的 $k$ 至多 $O_A(L)$ 个，位置可很高。段内阈值和两高度端点变化至多 $O_A(E^{-4})$，因为 $|r_X'|\ll E$，$|t|/y\ll_A E^2$。式 (9) 的误差更小。每个 $k$ 除了长度 $O_A(E^{-2})$ 的有界个小弧之外，冻结、未冻结和真实局部根三个判定都相同。这里用任意实数 $v$ 下
$$
 |\{\phi:|\cos\phi-v|\le h\}|\ll\sqrt h .
$$
将 $k$ 范围在两端各扩大固定常数即可覆盖可能的端点进入。

对 (10) 和所有例外小弧分别用 [扇形公式 (7)](hecke.md) 作差。因 $X/E\le Xy\le2X$，每条弧误差为 $O(Xe^{-c_4\sqrt L})$，其中 $c_4>0$ 可取为式 (7) 的 $c_3/2$。把冻结条件换回未冻结条件，在积分侧也仅损失同样的小弧质量。于是可以把素理想和按每个 $\nu$ 换为
$$
 \frac6m\frac{X\,dy}{\log(Xy)}\frac{d\phi}{2\pi},
$$
并在其下使用 (10) 以 $y$ 代 $y_0$。整项误差至多
$$
 O_{A,\eta,S}(X L/E+X E^{-2}+LX E^6 e^{-c_4\sqrt L}).
$$
取 $8a<c_4$。把各 $k$ 对应角段合并，令 $\phi\equiv\theta_\nu-t\log(Xy)\pmod {2\pi}$。逐列代换后 Jacobian $\log(Xy)$ 恰消去范数密度中的分母。$y>1$ 时阈值大于 $1$，故积分上界为 $1$。这得到 (8) 的连续主项。

最后由 [可能抵消的位置预算 (3)](divisor.md)，全局正零阶至多比局部计数少
$O_{A,\eta,S}(X^{2/3}L^3)$。这里用 $B=6X^{1/3}L$ 和每个位置至多两个局部根。取 $c=a/2$ 即证 (8)。

## 长度固定的窗与自然边界

对 $X^{-1/2}\le y\le1$，(8) 中角的指示函数沿 $t$ 的周期至多 $4\pi/L$，平均为 $\arccos r_X(y)/\pi$。任意区间积分的余项为 $O(1/L)$。又
$$
 \int_0^1\arccos(y^{1/3})\,dy=\int_0^{\pi/2}\cos^3 v\,dv=\frac23,
$$
而 $y\ge X^{-1/2}$ 上把 $y^{1/3}$ 换成 $r_X(y)$ 的积分误差至多
$$
 \frac1L\int_0^1\frac{y^{1/3}|\log y|}{\sqrt{1-y^{2/3}}}\,dy
 =O(1/L).
$$
更小的 $y$ 只占 $O(X^{-1/2})$。故一致有
$$
 N_X(J)=\frac{2|J|}{\pi^2}X+O_{A,\eta,S}(X/L).                       \tag{11}
$$
任一固定正长度高度窗有无穷多个不同零点。宽度固定且离 $1/3$ 正距离的闭矩形中只能有有限多个零点，因为 $H_\eta$ 亚纯且非恒零。因此直线 $\Re x=1/3$ 的每个点都是右侧零点的聚点。亚纯函数在一个内点即使有极点也不能有这样的零点聚集。**整条直线是亚纯自然边界。**

## 对数尺度和更窄的窗

定义连续函数
$$
 G(t,T)=\frac3{\pi m}\sum_{\nu\in\mu_m}
 \int_0^1\mathbf1_{\{\cos(\theta_\nu-T-t\log y)>y^{1/3}\}}\,dy .
$$
它对 $T$ 以 $2\pi$ 为周期。两边相等的 $y$ 集合测度为零，因为两函数在 $(0,1)$ 实解析且不恒同。由控制收敛得连续性，并在 $t$ 的任意紧区间上一致有
$$
 F_X(t)=G(t,tL)+o(1).
$$
后一结论可反证，抽子列使 $t$ 与 $tL\bmod 2\pi$ 同时收敛，再对积分用同一个零测集论证。特别地，对固定有界区间 $I$ 和紧集内的中心参数 $t_0$，
$$
 N_X(t_0+I/L)
   =\frac XL\left(\int_I G(t_0,t_0L+u)\,du+o(1)\right).              \tag{12}
$$
在 $t_0=0$，
$$
 G(0,u)=\frac3{\pi m}\sum_{\nu\in\mu_m}
                       (\cos(\theta_\nu-u))_+^3 .
$$
若 $t_0\ne0$，则任意 $T$ 下 $G(t_0,T)>0$，因为 $t_0\log y$ 在 $y\downarrow0$ 时扫过任意多周。故在避开零的紧高度集上，$G(t,T)$ 对所有相位有正下界。由 (8)，对该集内所有中心 $t$ 以及长度 $h$ 满足 $hL\to0$、$h e^{c\sqrt L}\to\infty$ 的窗，甚至一致有
$$
 N_X([t-h/2,t+h/2])\sim Xh\,G(t,tL).
$$
当 $m\ge3$，总有某个 $\nu$ 的余弦至少 $\cos(\pi/m)>0$，故在 $t=0$ 也有正下界，此时紧集可包含零。
