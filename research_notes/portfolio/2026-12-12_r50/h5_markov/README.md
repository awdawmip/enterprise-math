# BRC H5　定常两态符号下的反演、估计和六值分类

[一般次数混合](../brc_h5/README.md)的终端反演有指数损失。对[原定常对称符号链](https://github.com/awdawmip/enterprise-math/blob/b61af8438886a3c1eb8ff53297447837bd2ee507/experiments/brc_hidden_residual_20261003_fca717/HIDDEN_CORRELATED.md)，混合区间上的最坏 TV 逆条件数只按 $n^2$ 增长。单次读数的全部一阶参数信息由**一个显式六次多项式**渐近提取。原六个相关参数同时分类、每类成功概率至少 $2/3$ 时，只读一个分量所需独立样本数渐近为 $1.2671364381\,n^4$，读出全部隐藏分量约为 $0.11585247434\,n^4$。

## 模型

固定步序 $n$，对称初始符号 $\epsilon_1=\pm1$ 各半，转移概率为
$$
    \Pr(\epsilon_{t+1}=v\mid\epsilon_t=u)=(1+\rho uv)/2 .
$$
若从原链的 $\epsilon_0$ 开始，先对它求和即得这里的对称初始分布。独立均匀六轴路由 $I_t$ 与整条符号历史独立。保留
$$
 X=\sum_t\epsilon_t e_{I_t},\qquad
 A=\#\{t:\epsilon_t=1\},\qquad S=\sum_i X_i=2A-n,\qquad
 H=X-\tfrac16 S\mathbf1,\qquad T=6H .
$$
每次仅观察一次终端 $T$ 的前 $k$ 项，$1\le k\le5$。由置换对称可换成相同数量的任意固定坐标。$k=5$ 时第六项由零和确定。重复样本各自全程独立，决策允许随机化。内部参数取 $\tau=(1+\rho)/(1-\rho)$，记 $p_\tau$ 为 $A$ 的概率律，$P_\tau$ 为读数律。

## 四项结论

**一　内部参数的尖锐反演。** 取任意固定区间 $0<a<b<\infty$，对 $\tau,\tau'\in[a,b]$，
$$
 \sup_{\tau\ne\tau'}
       \frac{\mathrm{TV}(p_{\tau'},p_\tau)}
            {\mathrm{TV}(P_{\tau'},P_\tau)}
           \sim\frac{\varphi(1)}{a C_k}n^2,\qquad
 \mathrm{TV}(P_{\tau'},P_\tau)
        =(C_k+o(1))\frac{|\tau'-\tau|}{n^2}.
$$
$\varphi$ 为标准一维 Gaussian 密度，$C_k=\frac12\int|B|\gamma>0$，其中 $\gamma$ 是定常路由的一步中心协方差给出的 Gaussian 密度，$B$ 见[统计量公式](scores.md)。误差对任意小的参数差一致。[格点证明](local.md)逐类保留 $A\bmod3$，没有从共同弱极限直接推断点概率。

**二　统计信息和可实现估计量。** 单样本 Fisher 信息为 $(I_k+o(1))/n^4$，对应参数为 $\tau$。几种读出均有有理常数

| 读出项数 $k$ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| $I_k$ | $64/45$ | $485/144$ | $53/9$ | $83/9$ | $140/9$ |
| $J_k$ | $8/15$ | $13/12$ | $5/3$ | $7/3$ | $10/3$ |
| $b_k$ | $-608/1125$ | $-559/576$ | $-11/9$ | $-43/36$ | $-10/9$ |

令 $x=H/\sqrt n$。联合读出时设 $Q_2=\sum x_i^2,\ A_j=\sum x_i^j$，则
$$
 B=18 A_3^2-27 A_4+\tfrac92 Q_2^2+6Q_2-\tfrac53 .
$$
对任意 $k$，用[同一生成式](scores.md)给出的 $B$ 作样本均值 $\overline B$，则 $1+(n^2\overline B-b_k)/I_k$ 对 $\mathbb E S^2/n$ 精确无偏。通过原方差公式反求内部参数即达渐近信息界。对比直接使用原径向六阶均值，在联合读出下达到相同渐近方差所需的样本数缩小为 $32/44835$。即使给径向六阶量加最佳低次径向多项式修正，仍需 $B$ 所需样本的 $147/4$ 倍。该比较限于这两类矩均值估计。

**三　最少样本数的前因子。** 设 $z_p$ 为标准一维 Gaussian 分位数。已知两个不同内部参数，若要求两边误判均不超过 $1/3$，所需最少样本数为
$$
          N_{\rm pair}\sim\frac{4z_{2/3}^2}{I_k}
                             \frac{n^4}{|\tau'-\tau|^2}.
$$
若内部参数未知且只知 $\tau\in[a,b]$，要求至少 $2/3$ 概率在绝对误差 $\epsilon$ 内，则对任意 $\epsilon_n\downarrow0$，
$$
              N_{\rm est}\sim\frac{z_{5/6}^2}{I_k}\frac{n^4}{\epsilon_n^2}.
$$
[证明](testing.md)包括似然比极限、相邻对下界、显式估计量及换回 $\rho$ 误差的常数。对同样的内部参数任务，单坐标相对于联合读出需要的样本倍数趋于 $I_5/I_1=175/16$。

**四　原六个参数含两端点。** 对
$\rho=-1,-1/2,0,1/2,3/4,1$ 同时分类，
$$
      N_{\rm six}\sim C_* n^4/I_k,\qquad
             1.802149600811126<C_*<1.802149600891674 .
$$
[六值证明](six.md)从四个混合参数的间隔解出唯一常数，并给出逐对比较的全部端点情况。原始两端点 $-1,+1$ 在 $n\bmod6=2,3,4$ 时一个样本即必能区分，在余数为 1、5 时最少样本数渐近为 $4z_{2/3}^2 n/J_k$，在余数为零时渐近为 $4z_{2/3}^2 n^2/I_k$。任选一个固定内部参数与一个端点对比，充分大时只需一或两个样本。

## 来源与复算

2026-12-13，知情可移植作者 `EM-DVR-3EFD0A`，衔接[原任务书](../../../../research_tasks/BRC_BASELINE_RESIDUAL_HIDDEN_RESIDUAL_20261003.md)、`EM-DIRECT-A48630` 的[原定常六值报告](https://github.com/awdawmip/enterprise-math/blob/b61af8438886a3c1eb8ff53297447837bd2ee507/experiments/brc_hidden_residual_20261003_fca717/HIDDEN_CORRELATED.md)（Git blob `e2a48f9d3bc1e335360f24c8932cfbeda329789a`）、[次数识别与后续问题](../../../portable_direct/BRC_H5_SIGN_COUNT_IDENTIFIABILITY_AND_SHARP_MOMENT_HIERARCHY_20261202_cee30eb7.md) 和[一般逆条件数](../brc_h5/README.md)。原有界验算的身份与结果不变。本目录仅为新增作者推导，未作原生登记、独立审查或接纳。

从本目录用 Python 3.12，保留断言。

```bash
set -eo pipefail
python3 -BI -S checks.py | cmp - checks.json
python3 -BI -S normal.py | cmp - normal.json
```

[checks.py](checks.py) 核对并复用[原步包适配器](../brc_h5/check.py)，绑定 [brc_transport.py](../../../../src/enterprise_math/brc_transport.py) 与 [brc_histogram.py](../../../../src/enterprise_math/brc_histogram.py) 源码摘要。每步在原六维有符号坐标上作六个等质量的 `Affine` 平移。原标签由步序、符号及轴给出，重数 1，质量 $1/6$。对 $n=1,2,3$ 共 14 条符号词调用 `EffectHistogram.then` 与 `evaluate`，核对同次数词的读数分布、分离余类和 70 个符号词与读出选择的精确统计量恒等式，涉及 1884 条有序符号与轴路径。不同 $k$ 共享这些路径。

由原平移复合，固定符号词后，终端条件质量只依赖正步次数，因独立均匀选轴把任何步序置换变成等概率双射。故对本次终端读数，可先以 $(A,\epsilon_n)$ 保留下一步转移所需的符号状态，分别累加正质量与路径数，再按次数取条件轴读数。核验还对六个原参数逐步比较至 128 步的符号和方差、实际非零词数及端点余类，并在前三步核对逐词质量。未声称生成全部 128 步六轴直方图。[checks.json](checks.json) 给出记录。[normal.py](normal.py) 以有理多项式外包统计极限中的积分，复核 [normal.json](normal.json) 所存常数界。

沿用冻结 P000 V5 的完整 X6 基础。$n$ 为演化步序，$H,T$ 是终端读出，未增加原生空间、Cell 或物理时间标定。统计多项式可取负值，原支路质量均非负。连续函数用于有限离散质量系数的极限与误差分析。实相关参数用于该概率族的解析延拓和估计论，程序的原链均用有理权重。本稿不覆盖参数随 $n$ 趋于端点的统一过渡、非均匀轴路由、符号与轴耦合或需要恢复完整历史的操作。可继续判定端点邻域内余类信息与六阶信息的交接尺度。
