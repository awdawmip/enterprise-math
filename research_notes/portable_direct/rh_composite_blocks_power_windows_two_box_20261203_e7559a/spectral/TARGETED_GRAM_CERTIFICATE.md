# 有限高斯谱包：以目标 Schur 补替代全局最小特征值

日期：2026-12-03（UTC）。作者分支：finite_tail / spectral。
固定前驱：Round16 Source `27c758e11b3d34d8da630223b6b36fbc382b5c97`。
本附录仅改善前驱有限输入的条件常数，不声明已取得实际离线零点或完整谱包认证。

## 1. 精确的目标系数不等式

沿用前驱有限谱包 \(\mathcal P\)。重复零点先合并，令

\[
f_j(v)=e^{z_jv},\qquad
\mathsf G_{ij}=\int_0^1\overline{f_i(v)}f_j(v)\,dv.
\]

不同指数使 \(\mathsf G\) 正定。固定目标零点的索引 c，定义

\[
\boxed{\lambda_c^{\rm tar}
=\frac1{(\mathsf G^{-1})_{cc}}
=\mathsf G_{cc}-\mathsf G_{cJ}\mathsf G_{JJ}^{-1}\mathsf G_{Jc}>0,}
\qquad J=\mathcal P\setminus\{c\}.
\tag{1.1}
\]

单元素包按 \(\lambda_c^{\rm tar}=\mathsf G_{cc}\) 理解。
对任意复系数向量 C，配方给

\[
\boxed{\int_0^1\left|\sum_j C_j e^{z_jv}\right|^2dv
\ge\lambda_c^{\rm tar}|C_c|^2.}
\tag{1.2}
\]

这也是在仅固定目标系数 \(C_c\)、其余系数任意时的最优常数：
取 \(C_J=-\mathsf G_{JJ}^{-1}\mathsf G_{Jc}C_c\) 达到等号。
又因

\[
(\mathsf G^{-1})_{cc}\le\|\mathsf G^{-1}\|=1/\lambda_{\min}(\mathsf G),
\]

有

\[
\lambda_c^{\rm tar}\ge\lambda_{\min}(\mathsf G).
\tag{1.3}
\]

因此这项替换不会使前驱常数变差。

## 2. 在原高斯证明中的准确替换

第16轮给定实际离线零点 \(\rho_0\)，取有限高度内最大实部零点
\(\rho_c=\beta_c+i\gamma_c\)，并令

\[
z_\rho=(\rho-\sigma-i\gamma_c)+h(\rho-\sigma-i\gamma_c)^2,
\qquad r_c=\Re z_{\rho_c}>0.
\]

在区间 \([M,M+1]\) 上取 \(C_j=A_j e^{z_jM}\)，(1.2) 给

\[
\int_M^{M+1}\left|\sum_{\rho\in\mathcal P}A_\rho e^{z_\rho t}\right|^2dt
\ge\lambda_c^{\rm tar}|A_{\rho_c}|^2e^{2r_cM}.
\tag{2.1}
\]

置

\[
B_c=\min\{1,|A_{\rho_c}|\sqrt{\lambda_c^{\rm tar}}\}.
\tag{2.2}
\]

前驱所有后续步骤只使用其原 \(B_0\) 所保证的 (2.1)，故可全部以 \(B_c\)
替代 \(B_0\)。具体地，前驱阈值可改为

\[
M_c=\max\left\{1,
\frac{\log(656/B_c)}{r_c+q},
\frac{\log(24/B_c)}{15h},
\frac{\log(2592/B_c)}{r_c+3}\right\},
\tag{2.3}
\]

其中 \(q=\sigma-1/2-h(\sigma-1/2)^2>0\)。
对每个 \(M\ge M_c\)，原两侧窗口能量下界成为

\[
\boxed{\int_{e^{(1-\varepsilon)M}}^{e^{(1+\varepsilon)(M+1)}}
\frac{G(x)_\pm^2}{x^2}\,dx
\ge\frac{B_c^2}{8}\sqrt{2\pi hM}\,e^{(2\beta_0-1)M}.}
\tag{2.4}
\]

这里没有更改高斯尾、半线截断、未调制平均或整数转换的任何费用。
\(B_c\ge B_0\)，所以 (2.3) 的阈值不超过原阈值。

## 3. 目标对偶证书与真实留数下界

(1.2) 可用一个目标对偶函数表达。若 \(\psi\in L^2[0,1]\) 满足

\[
\langle\psi,f_j\rangle=\delta_{cj}\quad(\text{所有 }j),
\qquad \|\psi\|_2^2\le D_c,
\tag{3.1}
\]

则 Cauchy–Schwarz 直接给

\[
\int_0^1\left|\sum_jC_jf_j\right|^2\ge |C_c|^2/D_c.
\tag{3.2}
\]

最小范数对偶在有限跨度内的系数为 \(\mathsf G^{-1}e_c\)，其范数平方
为 \((\mathsf G^{-1})_{cc}\)。因此有限认证只需取得目标常数的下端，
不必把最坏方向的全矩阵最小特征值作为最终条件常数。
认证时仍须严格处理积分、矩阵求解及其误差；近似正交不能无费用地当成 (3.1)。

实际原核的留数是

\[
a_\rho=-\frac{(2^\rho-1)(2^\rho-2)}{\rho(1-\rho)},
\qquad A_\rho=m_\rho a_\rho.
\]

若目标零点已被认证在

\[
1/2<b_0\le\beta_c\le b_1<1,\qquad |\gamma_c|\le T,
\]

则由反三角不等式及 \(|\rho(1-\rho)|\le\gamma^2+1\)，

\[
\boxed{|A_{\rho_c}|\ge
\frac{(2^{b_0}-1)(2-2^{b_1})}{T^2+1}.}
\tag{3.3}
\]

这里只使用重数 \(m_c\ge1\)。原高斯证明不需要包内其他留数的逐项相位
或逐项大小证书：它们在 (1.2) 中是任意系数，在谱尾费用中使用已证的
全体绝对质量界。数学上也不需要把每个重数单独代入一个数值系数下端。

不过，完整谱包、不同零点位置以及有限高度内最大实部的前提仍然必须成立。
实际数值流程为证明完整性或定位而需要的重数核对没有被豁免。
本附录没有把留数下界误写成自动完成了这些前提。

## 4. 仅有非零系数下界不能消除条件费用

一个直接的有限指数例子说明为什么不能仅凭每个系数都有固定正模下界，
就断言每个长度1的参数区间有统一的归一化能量下界。
取两个频率相差 \(\delta>0\)，系数均为1。令 \(M=\pi/\delta\)，则

\[
e^{i\gamma(M+v)}+e^{i(\gamma+\delta)(M+v)}
=e^{i\gamma(M+v)}(1-e^{i\delta v}).
\]

所以

\[
\int_0^1\left|e^{i\gamma(M+v)}+e^{i(\gamma+\delta)(M+v)}\right|^2dv
\le\delta^2\int_0^1v^2dv=\delta^2/3.
\tag{4.1}
\]

两个系数始终为1，而右侧可任意小。共同实部 \(r\) 只会在归一化后
多出有界的 \(e^{2rv}\) 因子。它说明“系数下界”本身不是固定长度区间
的无条件条件数下界。

这是有限指数类中的信息障碍，不是关于实际 ζ 存在任意近零点对的断言。
本稿既不假设零点间距，也不从此例否定实际 ζ 可能有更强结构。

## 5. 核查范围

新内容全部是有限维线性代数和准确代数推导，没有新外部文献事实。
`certify_power_window_parameters.py` 附带一个精确有理 \(2\times2\) 正定矩阵
检查，核验目标 Schur 补与最小特征值的比较方向及完成平方的常数。
该例不冒充实际 ζ 谱包的数值认证。
