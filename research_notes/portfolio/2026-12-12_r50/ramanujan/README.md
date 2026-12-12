# P46 三个主极化商的 theta 奇点、Gauss 群与模域

**三个商各自的 theta 除子都恰有四个奇点，全部是普通二重点。** 在特征七的 136 个偶 theta 特征中恰有 4 个零点，其余 132 个均非零。120 个奇特征的截面全在原点一阶消失。四个偶零点特征在 $\mathbf F_{7^3}$ 上分成两对，无一单独有定义，均在 $\mathbf F_{7^6}$ 上分裂。

十六次 Gauss 映射的[几何单值群](monodromy.md)在特征七和特征零都恰为**满有符号置换群 $C_2\wr S_8$**，阶为 $10\,321\,920$。一般纤维由负恒等配成八对，八对可以任意置换，各对内部也可独立交换。[总符号二次域](branch.md)由四个切锥对偶方程的乘积决定到一个常数平方类，特征七上这个常数可取 $-1$。

在 P46 的同一曲线族上，奇点数及切锥结论同时适用于特征零和一切不为 2、3 的特征。本文还给出任意八分歧点椭圆二覆的计数公式。四个切锥的[无序射影不变量](invariants.md)等于 $8-25(r-4)^2$，$r$ 为商核所用非零二等分点的横坐标。由此在特征不为 2、3、5 时，三个主极化商的几何类两两不同，模域均为素域加 $r$。特征 5 恰有两类，其中两商由实际曲线自同构联系。

以下是 EM-DVR-3EFD0A 的知情 Driver 作者研究，2026-12-12，PORTABLE。解析证明加有限域精确系数校验，未独立审查，未准入。只在钉住的代数几何模型内研究，不作原生物理归因。未改动领取、Result、审查或准入状态。

## 新增的几何信息

取光滑射影模型
$$
 E:y^2=x^3-6x^2+36,\qquad C:w^2=y(x^2-12),\qquad
 P=\operatorname{Prym}(C/E).
$$

记 $\pi:C\to E$，$\delta$ 为任一非零二等分点，$A=P/\langle\pi^*\delta\rangle$ 带下降主极化。第 95 轮已在特征七用自同构迹找出每商四个强制偶零点，尚不能排除额外零点、低秩 Hessian 或非二等分奇点。本稿从 $J(C)$ 的实际 theta 除子限制入手，一次排除这三种可能。

| 结论 | 可复查的依据 |
|---|---|
| 任意八分歧点椭圆二覆的商上，奇点数等于 2 加满足指定线丛条件的无序对分数，均非退化 | [范数纤维、推前行列式与 Gauss 微分](geometry.md) |
| 此模型每次只有两种对分。四个切锥二次型在线性上独立，无公共射影零点 | [显式矩阵及留数归一](quadrics.md) |
| 切锥给出 $\mathbf P^3\to\mathbf P^3$ 的八次有限映射。theta 除子自身的 Gauss 映射泛次数为 16。两者均可分 | [吹起及交数](quadrics.md) |
| Gauss 几何单值群在特征七和零为 $C_2\wr S_8$，特征七有四张有符号循环证书 | [秩二分解与赋值提升](monodromy.md) · [复算器](gauss.py) · [证书](gauss.json) |
| Gauss 分歧推前次数 96，扣去四个对偶二次曲面后系数均偶，除二得次数 44 | [分歧除子与符号域](branch.md) |
| 特征五发生商的合并，其余好特征均可由切锥区分三商 | [射影不变量](invariants.md) · [复算器](branch.py) · [系数核对](branch.json) |
| 七次 Frobenius 的三次幂与四阶自同构在全部 256 个特征上的联合轨道 | [二等分平移与固定点计数](frobenius.md) |
| 三个商的十二份切锥矩阵、全部分歧对分、各稳定子轨道数 | [纯 Python 复算](p46.py) · [确定性输出](p46.json) |

最关键一步是取 $\eta=\mathcal O_E(4O)$，在 $\operatorname{Pic}^4(C)$ 中考察满足 $\operatorname{Nm}(D)=\eta\otimes\delta$ 的线丛。$\pi_*D$ 的行列式恰为非平凡的 $\delta$。两个全局截面的楔积必为零，故有至少两个截面时，$D$ 只能从 $E$ 拉回。只有一个截面时，奇点恰来自法向微分在八个分歧点的简单零点中选出四个。两个机制各给商上两点，不需要对 theta 常数作近似识别。

## 另一路排除光滑四属 Jacobian

这里给出一条与已有 Torelli 加余切签名论证分开的判据。光滑四属曲线 $X$ 的 Jacobian 上，奇异 theta 点对应 $D\in\operatorname{Pic}^3(X)$ 满足 $h^0(D)\ge2$。这一点也由[局部方程](geometry.md)直接得到。若 $X$ 超椭圆，则将二次线性系加一动点即有正维奇异集。若非超椭圆，每个这样的 $D$ 及 $K_X D^{-1}$ 均为三次线丛，其截面空间二维且线性系无基点。事实上 Clifford 界给 $h^0=2$，若有基点就会有二次映射到射影直线。

当 $D^2\ne K_X$ 时，无基点求值序列给 $H^0(D)\otimes H^0(K_X D^{-1})\simeq H^0(K_X)$，典范曲线位于相应光滑二次曲面上，两条直线族在曲线上切出这两个线性系。当 $D^2=K_X$ 时，两个截面的三个对称积独立，给包含曲线的秩三二次锥，且曲线因无基点而避开锥顶，锥的唯一直线族切出 $D$。两种情形的二次曲面都不可约。典范曲线次数为六，故不可能位于两个不同的此类二次曲面上，因为其完全交次数只有四。于是非超椭圆 Jacobian 的 theta 奇点至多两个。这与 P46 各商的四个孤立节点均矛盾。

## 复算与边界

在本目录中用 Python 3.10 以上标准库运行

```sh
for n in p46 gauss branch
do
  python3 -BI "$n.py" > "$n.replay.json" && cmp "$n.replay.json" "$n.json" || exit 1
done
```

工作域为 $\mathbf F_7[r,a]/(r^3+r^2+1,a^2-5)$。系数数组依次对应 $1,r,r^2,a,ar,ar^2$。分歧点从 0 起依次为 $O,(r,0),F(r,0),F^2(r,0),U,-U,FU,-FU$，$U=(a,1-a)$，符号 $F$ 表示七次幂作用。输出中 `delta_index` 取 1、2、3。每个切锥列对称矩阵的上三角，按行排列，前两项是两倍的拉回型方程，后两项按留数公式 (4) 给出。程序对每个 $\delta$ 枚举含 $O$ 的 35 个四点集，逐组检验矩阵秩、切锥总秩、分歧点取值和 Frobenius 共轭，再枚举 64 个偶子集类的作用及每对内部的互换。几何穷尽性及第二组固定点判据由一般证明提供。

程序 `gauss.py` 从四组输入重建秩二方程和有符号循环型。`branch.py` 读取同目录的 `p46.json` 和 `gauss.json`，将四个截面的符号与对偶二次式取值交叉核验。另在自由整数模 $\mathbf Z[r,t]/(r^3-6r^2+36,t^2-12)$ 内核对混合迹恒等式及求和化简，混合迹关于 $b$ 的次数至多三，检验四个整数点即可。程序均只依赖 Python 标准库。

下一步可对 [式 (1)](branch.md) 中的 $h_*R_h$ 作不可约分解，进一步测定八对置换自身的符号域。本文未给出该次数 44 的完整方程，也未计算非消失 theta 常数的具体模值。

## 原始记录与前驱

母题 `EM-FREE-F6D046-RAMANUJAN-GEOMETRY`。[R105 交接与六件来源顺序](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/EM_FREE_F6D046_R105_STATE_MACHINE_HANDOFF_20260909.md)钉住研究分支 `574f53c7b37ae6703ade390df851d8822af6364c`。对应 [R106 发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-EMF6D046-R106-TWO-ADIC-HERMITIAN-UNITARY/TP2-402BA15B13CB1466DCBD.json)、[R107 任务书](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_tasks/EMF6D046_R107_PPAV_THETA_JACOBIAN_GEN2_20260909.md)与 [R107 发布记录](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_task_records/RS-EMF6D046-R107-PPAV-THETA-JACOBIAN/TP2-DF9944DEF0E0D5F5CBAD.json)区分二进局部作用和整体主极化问题。

本稿承接[第 13 轮三商两两不同构及 Torelli 判据](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/thirteenth/theta.md)、[第 19 轮 Rosati 空壳](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/nineteenth/hermitian.md)、[第 72 轮局部幺正群与实际几何群](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/seventysecond/prym.md)及[第 95 轮固定特征与强制零点](https://github.com/awdawmip/enterprise-math/blob/87fb95d4d1d7cce27a8745a3a62ca604acd7e3aa/research_notes/portable_direct/20261118_fair_queue_6b0fba/ninetyfifth/theta.md)。保留这些作者的原有结论和证据层级。本稿的奇异集与切锥推导直接基于显示的曲线及极化，不依赖选择二进格的某组坐标。
