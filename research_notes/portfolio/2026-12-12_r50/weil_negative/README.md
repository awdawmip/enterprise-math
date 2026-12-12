# 固定形状的一对平移、负方向个数与零点偏离

沿用[原归一化](../weil/README.md)，$Q$ 为 Riemann–Weil 形式，$L$ 为物理支撑半宽。本文从三个角度探查非临界零点会如何影响 $Q$，不依赖任何已验证的零点高度。所有结论都允许零点重合，除明确的不同点计数外，显式公式中的零点均计重数。

## 1. 只需一列非负偶函数的判据

令
$$
 \eta(x)=e^{-7x/2}\mathbf1_{[0,1]}(x),\qquad
 g=\eta*\eta,\qquad h=g*g,\qquad
 c=\left(\frac{1-e^{-4}}4\right)^4 .
$$
写 $f_L^\pm(x)=g(L-x)\pm g(L+x)$。取**任意固定** $p>0$，$L_n=(p/2)\log n$。下列每一条均与 RH 等价。

- 对所有充分大的正整数 $n$，$Q(f_{L_n}^+)\ge0$。
- 对所有充分大的正整数 $n$，$Q(f_{L_n}^-)\ge0$。
- 对所有充分大的正整数 $n$，有完全由素数幂给出的单边界
$$
 \sum_{m\ge2}\frac{\Lambda(m)}{\sqrt m}\,
       h\!\left(\log\frac{n^p}{m}\right)
 \ \le\ c n^{p/2}+10^{-4}. \tag{1}
$$

第三条在每个 $n$ 只需 $e^{-4}n^p\le m\le n^p$ 的有限和。第一条只取实非负偶函数，第二条只取实奇函数。两者都用连续、分段光滑的测试函数，属于原来的形式域。若只想用整数采样点，(1) 可选 $p=1$，也可单独选 $p=10$ 或其它大的正整数。

更一般地，令 $\Theta=\sup_\rho\Re\rho$，取 $0\le d<1/2$。将 (1) 的 $10^{-4}$ 换成 $10^{-4}n^{pd}$，即等价于 $\Theta\le1/2+d$。也可将余项换成某个未指定常数乘 $n^{pd}$，结论不变。详见[单边判据](scalar.md)与[常数的有理估计](mass.md)。关键是沿固定幂次取样不会改变正、负两侧各自的增长指数。这一步允许 $\Theta$ 没有被任何零点达到。

## 2. 负方向能识别多少个偏离

设
$$
 \mathcal Z_+=\{(\sigma,\gamma):\rho=1/2+\sigma+i\gamma,\,
             \zeta(\rho)=0,\ 0<\sigma<1/2\}.
$$
这一集合按不同点计，纵坐标的正负两支都保留，重数不增加方向数。对每个正整数 $k$ 定义
$$
 s_k=\sup\big(\{s>0:\#\{(\sigma,\gamma)\in\mathcal Z_+:\sigma\ge s\}\ge k\}
             \cup\{0\}\big).
$$
特别地 $s_1=\Theta-1/2$。令 $\mathcal V_L$ 为支撑在 $[-L,L]$ 的原对数加权形式域，$F(t)=\int f(x)e^{itx}dx$。用下列两个空间的任一个及其对应范数，
$$
 \|f\|_D^2=\int\log(2+|t|)|F(t)|^2\frac{dt}{2\pi}
 \quad(f\in\mathcal V_L),\qquad
 \|f\|_1^2=\int(|f|^2+|f'|^2)dx\quad(f\in H_0^1(-L,L)).
$$
令
$$
 b_k(L)=\max\left(0,\,
 \sup_{\dim E=k}\inf_{0\ne f\in E}\frac{-Q(f)}{\|f\|^2}\right).
$$
则对这两种归一化分别有
$$
 \boxed{\quad\lim_{L\to\infty}\frac{\log(1+b_k(L))}{L}=2s_k.\quad} \tag{2}
$$
此外，原窗中的严格负方向最大维数 $n_-(L)$ 总是有限，且
$$
 \lim_{L\to\infty} n_-(L)=\#\mathcal Z_+,
$$
允许两边为无穷。方向数对两种空间相同。这里计负方向用的是原来的 $Q$。数值增长率 (2) 用了指定范数，未声称直接按 $L^2$ 归一化的负特征值也满足该式。[证明与显式负子空间](spectrum.md)。

## 3. 最右侧零点是否存在

假设 $s=s_1>0$。令 $\Gamma$ 为实部**恰等于** $1/2+s$ 的零点纵坐标集合，可为空。[端点算子证明](edge.md)给出更精确的判别。此处只取 $H^1_0$ 范数。存在一个半轴上的迹类算子族 $B(t)$，在迹范数下为一致几乎周期函数，且
$$
 e^{-2sL}b_k(L)=\operatorname{sing}_k(B(L))+o(1).
$$
$\operatorname{sing}_k$ 表示第 $k$ 个奇异值。右侧奇异值对 $t$ 的下确界在 $k\le\#\Gamma$ 时严格为正，超过该数时恒为零。对正特征值也有相同的主项。于是即使 $s_k=s_1$，仍能区分该上确界被至少 $k$ 个不同零点达到，还是只由其它零点逼近。

## 4. 核对与边界

- 在本目录运行 `python3 -BI verify.py | cmp - checked.json`。Python 3.10 以上标准库，[本目录程序](verify.py)使用[此前的有理对数函数](../weil/verify.py)，核对四次卷积在四个单位区间的多项式系数及无条件零点权重总量上界。[输出](checked.json)中 `ppt` 表示以 $10^{-12}$ 为单位向外取整，包含两个程序的 SHA-256。无限和、紧性及谱渐近均由解析证明给出。
- (1) 对任意固定 $p$ 的最终成立尚未得到验证，(2) 未给出右端的实际数值。上述结果只给判据和条件分支，不推断存在偏离临界线的零点，也不证明 RH。此前[从局部零点簇构造负方向](../weil_local/README.md)给出单窗定量界，本文研究大窗下多个负方向。
- 母题 [EM-RH-WEIL-COMPACT-WINDOW-POSITIVITY](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json)，R50，Driver EM-DVR-3EFD0A 作者线，子代理 weil 推导及复算。原[小窗任务](https://github.com/awdawmip/enterprise-math/blob/5917ac9575795f1e89fbea87b87ef4c001b23076/research_tasks/RH_WEIL_L5_SCHUR_CERT_20260909.md)条件与状态保持不变。本文未作独立审查，不主张文献优先权或 P000 原生认证。
