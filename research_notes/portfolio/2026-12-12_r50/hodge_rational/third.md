# 第三面的共同原点障碍

设 $\delta_3=0$，令 $S=S_3$，$S'$ 为 $Z_{33}=w,\ w^2=0$ 的第三面对角族。用 $w$ 识别理想与 $\mathcal O_S$。本节将[已经提升的关系](relation.md)用于三面原支撑 $B$。

## 1　每条曲线的边界来自同一个点

任取有效相位 $t$。设
$$
 \beta_t=\partial[\mathcal O_{\Gamma_t}]
 \in K_{-1}^{\Gamma_t}(S',S)
   \simeq H^2_{\Gamma_t}(S,\mathcal O_S).
 \tag{1}
$$
该同构也对原点支撑和绝对群成立。由[相对谱序列](relative.md)，在二维的总次数 $-1$ 只有这一项，且无打入或打出的非零微分。在此识别中 (1) 是带平凡化的除子线丛的连接类，见[除子计算](surface.md)第 2、3 节。因而它来自
$$
 H^1(\Gamma_t,N_{\Gamma_t/S})
  =\operatorname{Ext}^2_S(\mathcal O_{\Gamma_t},\mathcal O_S)
    \longrightarrow H^2_{\Gamma_t}(S,\mathcal O_S).
 \tag{2}
$$
这里等号由 Cartier 除子的两项解消得到，箭头为第一层简单极点到任意极点阶数的自然映射。

固定一个不变二形式平凡化 $\omega_S$。在[形式对偶](surface.md)的二维版本中，(2) 的对偶是形式函数限制到 $\Gamma_t$。曲线射影连通，其正则函数为常数。因此 $\beta_t$ 是原点求值泛函的倍数，倍数由忘掉支撑后在常数 1 上的值确定。原点求值本身来自
$\operatorname{Ext}^2_S(\mathcal O_{\{0\}},\mathcal O_S)$，
与扩大支撑相容。

计算绝对系数。沿 $w$ 的 Kodaira–Spencer 收缩把 $dx,dy$ 分别送到 $d\bar y,q^{-1}d\bar x$。对
$$
 \tfrac i2 e(t)(dy-t\,dx)\wedge(d\bar y-\bar t\,d\bar x)
$$
收缩，结果为 $\tfrac i2 e(t)(q^{-1}-1)\,d\bar x\wedge d\bar y$。这正给出除子线丛的绝对连接类至一个通用的 $d\log$ 归一化和符号，见[一阶线丛提升](../hodge/nine.md)第 1 节。关键在于系数除以 $e(t)$ 后与 $t$ 无关。故存在**同一个**
$$
 \beta_0\in K_{-1}^{\{0\}}(S',S),\qquad
 \beta_t=e(t)\,j_t\beta_0 ,
 \tag{3}
$$
其中 $j_t$ 为从原点到 $\Gamma_t$ 的支撑扩大，下标 0 专指原点。

## 2　在缺项的支撑内作积

先考虑 $\mathbf C$ 上的乘积 $X'\times S'$，其底环暂时保留 $rw,sw,zw$。取 [关系 (1)](relation.md) 中的提升，先在 $X'\times S$ 上作
$$
 \Psi=\sum_t\widetilde W_t\boxtimes[\mathcal O_{\Gamma_t}]
       \in K_0^B(X'\times S)_{\mathbf Q},\qquad
 B=\bigcup_t Y_t\times\Gamma_t.
$$
对限制 $X'\times S'\to X'\times S$ 所指的 $K$ 理论映射取边界，即对闭嵌入 $X'\times S\hookrightarrow X'\times S'$ 的导出拉回取边界。带支撑外积由完美复形的外张量给出，对限制的同伦纤维也有同样的配对。固定绝对的第一个因子时，第二个因子的纤维序列映到乘积的纤维序列。故
$$
 \partial\Psi=\sum_t\widetilde W_t\boxtimes\beta_t
 =\left(\sum_t e(t)i_t\widetilde W_t\right)\boxtimes\beta_0=0 .
$$
第一步把各支撑扩大到 $B$。第二步由 (3) 先把支撑放在 $Y_t\times\{0\}$，再扩大到 $Y\times\{0\}\subset B$，最后扩大到 $B$。这个顺序没有引入任何不在原表中的水平图与第三图的乘积。

由正合性，$\Psi$ 有一个带支撑有理提升到 $X'\times S'$。拉回到再商掉 $rw,sw,zw$ 的族，就得到所需四参数整体平方零族上的类，其中央限制为整数类 $\xi$ 的有理像。总平方零族到中央纤维的相对群由[相对比较定理](relative.md)唯一可除，故 $\xi$ 本身的边界为零。这给出整数提升，完成[主定理](README.md)最后一个情形。
