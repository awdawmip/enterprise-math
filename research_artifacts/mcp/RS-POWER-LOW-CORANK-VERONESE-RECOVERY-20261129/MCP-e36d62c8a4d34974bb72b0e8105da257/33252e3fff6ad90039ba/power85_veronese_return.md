# POWER R85 接续：三变量二次族的准确 Macaulay 次数与有限商恢复证书

日期：2026-11-30（香港时间）。作者身份：`EM-DIRECT-FCB02A`；Activity：`RA-A961EC29A79C28177BCEE152`。

任务：`RS-POWER-LOW-CORANK-VERONESE-RECOVERY-20261129`，publication `TP2-8A4C2D65BCCB2973E119`。本轮真实 CLAIM：`MCP-dd76be37e3296103deb58993`；run：`RUN-69ceb456da478d788ef91840`。这是知情接续的科学返回与可复算参考实现；尚未取得独立 Driver 审核，也未修改 POWER 主仓库实现。

## 1. 已有成果与本轮结论

最新比较基线为 [POWER R85 / 2937bc216e6ade1645d9581d783b8b1e51587604](https://github.com/awdawmip/power/commit/2937bc216e6ade1645d9581d783b8b1e51587604)。任务书冻结的 R79 三角形反例在 R81 已被修复；本轮精确复算仍得到三点完整表，予以复用。

R82 的 `solve_saturated_multivariate_veronese_scheme` 对三变量二次输入默认采用 Macaulay 次数 `D=5`，然后删除乘法不闭合的标准单项式。若单位元 1 未留在所得集合中，它返回 `POSITIVE_DIMENSIONAL_UNCLOSED` 且 `has_positive_dim_component=True`。这个推断过强：截断尚不能给出闭合代数，不等于原理想具有正维分量。

本轮完成三项数学与计算结果：

1. 对整个整数参数族
   \[
   I_t=(x^2-t^3x,\;xz-y^2,\;yz-t^3),\qquad t\in\mathbb Z\setminus\{0\},
   \]
   证明 \(\mathbb Q[x,y,z]/I_t\cong\mathbb Q[z]/(z^3-t^3)\)，给出唯一整数点 \((t^3,t^2,t)\) 及全部三个复数点的有限代数表示。
2. 对基 \(B=(1,y,z)\)，证明原生成元的边界关系 \(z^2-y\) 在总次数不超过 6 的 Macaulay 行空间中不可得，而在次数 7 可得。整个乘法表在次数 7 有显式证书。默认次数 5 的失败有准确的代数解释。
3. 实现带原生成元组合见证的有限商证书与自适应参考恢复。证书成功时完整恢复全部整数点，保留联合特征空间；次数预算不足返回 `INCOMPLETE_AT_DEGREE`。九类聚焦验证通过，包括换行基、旧三角形反例、非约化重根、空理想零集与盒/同余过滤。

这属于任务书允许的“声明次数或结构族”局部闭合。该三变量二次族的三条输入行独立，10D 单项式系数矩阵的线性核维数为 7；本返回不把它写成核维数 2 或 3 的实例。一般有限商证书也可用于低维核产生的消失关系，但未给所有输入的统一次数上界。

## 2. 对原函数的精确反例

取 \(t=1\)，令
\[
F=x^2-x,\qquad G=xz-y^2,\qquad H=yz-1.
\]
原理想等于 \((x-1,z^2-y,z^3-1)\)。复数点恰为
\[
(1,\omega^2,\omega),\qquad \omega^3=1,
\]
其中唯一整数点是 \((1,1,1)\)。因此它是零维且非空。

固定源码字节上的原函数结果为：

| 输入 | Macaulay 次数 | 原函数整数表 | `stickelberger_closed` | `has_positive_dim_component` |
|---|---:|---|---|---|
| \(I_1\) | 默认 5 | 空 | false | true |
| \(I_1\) | 6 | 空 | false | true |
| \(I_1\) | 7 | \((1,1,1)\) | true | false |
| \((x^2,xz-y^2,yz-1)\) | 默认 5、7 | 空 | false | true |
| 同一单位理想 | 8 | 空 | true | false |

后一个理想确为单位理想，显式证书是
\[
1=z^6x^2-(xz^3+1)z^2(xz-y^2)
 -(xz^3+1)(yz+1)(yz-1).
\]
所以空表本身既不能区分“证实无解”，也不能区分“截断不足”。

`repro_macaulay_degree.py` 从固定原文件抽取所需 AST 定义，并核对原 Git blob 字节。它没有重写被审函数，也没有执行整个 POWER/LLL/因数分解流水线。完整原输出保存在 `macaulay_degree_result.json`。对 \(t=\pm2\) 的原函数复算也重现相同状态变化。

## 3. 整个参数族的双向理想证书

更一般地，令 \(a=t^3\ne0\)，并记
\[
F=x^2-ax,\quad G=xz-y^2,\quad H=yz-a,
\]
\[
A=x-a,\quad B_2=y^2-az,\quad C=z^2-y,\quad K=z^3-a.
\]
下列恒等式在 \(\mathbb Q[a,x,y,z]\) 中成立：
\[
\begin{aligned}
a^2A&=z^3F-Az^2G-A(yz+a)H,\\
B_2&=zA-G,\\
aC&=zG+yH-z^2A,\\
K&=zC+H.
\end{aligned}
\]
因 \(a\ne0\)，它们证明 \(A,B_2,C,K\in I_t\)。反向有
\[
F=xA,\qquad
G=zA+(y+z^2)C-zK,\qquad
H=K-zC.
\]
故
\[
I_t=(x-a,z^2-y,z^3-a),\qquad
\boxed{\mathbb Q[x,y,z]/I_t\cong\mathbb Q[z]/(z^3-a).}
\]
由于 \(a\ne0\)，\(z^3-a\) 无重根，商维数恰为 3。对 \(a=t^3\)、非零整数 \(t\)，复数点为 \((t^3,t^2\omega^2,t\omega)\)，\(\omega^3=1\)；只有 \(\omega=1\) 给整数点。任何给定整数盒、整数多项式同余或原验收关系，只需对这个完整整数点集合继续精确过滤。

在列约定的基 \((1,y,z)\) 下：
\[
M_x=aI_3,\quad
M_y=\begin{pmatrix}0&0&a\\1&0&0\\0&a&0\end{pmatrix},\quad
M_z=\begin{pmatrix}0&a&0\\0&0&1\\1&0&0\end{pmatrix}.
\]
其关系为 \(M_z^2=M_y\)、\(M_z^3=aI\)。边界表用到 \(A,B_2,H,C\)，以及 \(yA,zA\)。代入上述原生成元组合后，其最大证明次数不超过 7；因此不必先构造使用 \((1,z,z^2)\) 时出现的次数 8 的 \(K\) 成员证书。

## 4. 次数 7 的必要性：一个双空间见证

定义总次数不超过 \(D\) 的原生成元 Macaulay 行空间
\[
\mathcal H_D=\operatorname{span}_{\mathbb Q}
\{mF,mG,mH:\deg m\le D-2\}.
\]
对次数不超过 6 的多项式定义线性泛函
\[
\boxed{\ell_a(p)=[z^2]p+a[yz^3]p+a^2[xz^5]p+a^2[y^2z^4]p.}
\]
它消去 \(\mathcal H_6\)：

- 所有允许的 \(mF\) 在这四个系数位上均不给非零贡献。
- 对 \(mG\)，仅 \(m=z^4\) 可能贡献，两项为 \(a^2-a^2=0\)。
- 对 \(mH\)，仅 \(m=z^2\) 与 \(m=yz^3\) 可能贡献，分别为 \(a-a=0\) 与 \(a^2-a^2=0\)。

而
\[
\ell_a(z^2-y)=1.
\]
所以 \(C\notin\mathcal H_6\)。第 3 节恒等式给出 \(C\in\mathcal H_7\)，从而
\[
\boxed{\min\{D:C\in\mathcal H_D\}=7.}
\]
这是一条关于指定生成元、指定边界关系和总次数截断的准确下界。它不声称所有基选择、所有消元方法都必须花到次数 7，也不把这一有限族的下界外推到一般多项式求解复杂度。

在非零参数缩放 \(x=t^3X,y=t^2Y,z=tZ\) 下，各原 Macaulay 矩阵只发生非零行、列缩放。固定列序的枢轴和正规形支撑不变，所以原 R82 删除选择器在 \(D=5,6\) 的失败模式由 \(t=1\) 传到整个非零整数参数族；\(D=7\) 的闭合亦然。

`verify_family_certificate.py` 对符号 \(a\) 精确核对全部 105 个允许的生成元单项式倍数及 \(\ell_a(C)=1\)，并核对双向理想恒等式。它支撑下界所需的完整有限检查，不以几个参数样本代替参数族证明。

## 5. 一般有限商证书

设 \(k=\mathbb Q\)，\(I=(f_1,\ldots,f_s)\subset k[x_1,\ldots,x_n]\)。取多项式 \(B=(b_1=1,\ldots,b_\mu)\)、\(\mu\times\mu\) 有理矩阵 \(M_i\)，以及 \(e=e_1\)。采用列约定，核验：

1. 对每个 \(i,j\)，给出原生成元的多项式组合
   \[
   x_ib_j-\sum_k(M_i)_{kj}b_k=\sum_lh_{ijl}f_l.
   \]
2. 全部 \(M_i\) 两两交换。
3. 对每个原生成元，\(f_l(M_1,\ldots,M_n)e=0\)。
4. 对每个基项，\(b_j(M_1,\ldots,M_n)e=e_j\)。

**定理。** 上述条件成立时，\(B\) 在 \(k[x]/I\) 中构成基，\(M_i\) 就是原商代数中乘以 \(x_i\) 的矩阵。因而 \(\dim_k k[x]/I=\mu\)，并给出了完整有限代数表示。

**证明。** 第一项说明 \(B\) 的剩余类线性张成空间含 1，且对所有变量乘法封闭；归纳可知所有单项式的剩余类均在其中，所以它张成整个商。

交换性使 \(p\mapsto p(M)\) 成为多项式环的表示。第三项使 \(p\mapsto p(M)e\) 消去 \(I\)：对 \(p=\sum_lq_lf_l\)，有 \(p(M)e=\sum_lq_l(M)f_l(M)e=0\)。于是得到良定线性映射
\[
\phi:k[x]/I\longrightarrow k^\mu,\quad[p]\mapsto p(M)e.
\]
第四项给出 \(\phi([b_j])=e_j\)，从而 \([b_j]\) 线性独立。结合张成性即得结论。乘法表由第一项确定。这里 \(k^\mu\) 配的是该表诱导的乘法，不是预设的逐坐标乘法。证毕。

这一证书不要求原理想约化，也不要求乘法矩阵可对角化。一般的 border basis 与交换乘法矩阵原理属于已有代数：参见 Kehrein–Kreuzer, *Characterizations of Border Bases*, Proposition 16（并追溯 Mourrain）。本返回使用显式的原理想成员关系及循环归一化写出一个便于独立复核的充分版本，研究增量在于本任务的反例、准确次数、状态修正与可核恢复实现，不主张重新发明一般商代数理论。

原文：[Characterizations of Border Bases](https://www.symbcomp.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/kreuzer/AlgebraicOil/Publications/049_Kehrein_Kreuzer_characterizations_of_border_bases.pdf)。

## 6. 全部整数点的恢复与联合关系保留

对每个 \(M_i\) 的特征多项式，精确取出其中的整数根，得到该坐标的有限候选超集。然后逐坐标取共同特征空间：
\[
E_{i}(a_1,\ldots,a_i)
=E_{i-1}(a_1,\ldots,a_{i-1})
\cap\ker(M_i^T-a_iI).
\]
只保留非零空间，并最终将得到的点代回所有原方程和合法性约束。

**完备性。** 每个整数零点 \(a\) 给出非零评价向量 \(v=(b_j(a))_j\)，且 \(v_1=1\)、\(M_i^Tv=a_iv\)。所以它每一步都不会被丢失。反向，共同特征向量给出商代数上的非零特征泛函；循环归一化保证其在 1 上非零，归一化后即为在该坐标点的评价，因此原理想消失。实现仍逐点检查原方程。

这种方法保留所有变量的共同空间；不会把各坐标投影单独取根后，将不相容的组合误认为原解。非约化点仍可恢复，重复根只输出一次；商代数保留代数维数，但点表本身不充当局部重数清单。

## 7. 参考实现与验证结果

`certified_quotient.py` 在精确有理数上构造原生成元的 Macaulay 行空间，并在 RREF 中同步携带多项式组合。它选择候选单项式基、构造列乘法矩阵、验证第 5 节四项条件；无单位闭合基或验证不成立时，只返回次数未闭合。证实 \(1\in I\) 时，返回含显式单位见证的 `EMPTY_CERTIFIED`。

同一声明次数下，所有生成元使用共同的移位次数上限。因而常数可逆行变换保持 Macaulay 行空间，固定列序的规范形与候选选择保持一致；原生成元组合证书则依实际输入改写。

`verify_quotient_examples.py` 的九类检查：

- 参数 \(t=1,2,-2,17\)，均从 \(D=5,6\) 未闭合到 \(D=7\) 三维有限商，并得到唯一整数点。
- 一次非平凡整可逆行基变换，得到相同基和乘法矩阵。
- 单位理想在 \(D=8\) 给出显式无解证书。
- R79 旧三角形三点反例，完整恢复 \((-2,2),(0,0),(0,1)\)。
- \((x^2,y-x)\) 的非约化双点，商维数 2、不同整数点只有 \((0,0)\)。
- \((xy)\) 的正维例，在没有提供维数证书时保留“未判定”。

另外核验盒边界、同余保留/剔除、八个符号恒等式及错误乘法表被拒绝。实际结果见 `quotient_verification.json`；运行环境 SymPy 1.14.0。

复算：

```bash
python verify_quotient_examples.py
python verify_family_certificate.py
python repro_macaulay_degree.py --power-root /path/to/power-at-2937bc2
```

最后一项也可使用交付包中的 `source_bundle.json` 离线复算；源码固定为 R81 blob `31b8976f281978ef5db8293a8699f62713a30360` 和 R82 blob `df25d504b4c70abac0a647dac60bcd2271c97dd5`。

没有重跑耗时裸 N 基准，也没有取得 Lean 形式验证。独立协作审查核对了证书证明、RREF 组合符号、共同特征空间完备性及双空间下界；这项交叉检查不等于项目规范独立 Review。

## 8. 成本与剩余任务

在 \(n\) 变量、声明次数 \(d\)、Macaulay 次数 \(D\) 下，本实现有 \(\binom{n+D}{n}\) 个多项式列，以及最多 \(s\binom{n+D-d}{n}\) 个输入移位行。精确行化简及原生成元组合可能产生大有理数；本返回没有将次数参数、系数位长或证书大小隐藏成常数。

在本参数族中 \(n=3,d=2,s=3,D=7\)，为 120 列、168 个移位行，闭合商维数恰为 3。算法从矩阵原输入到成员证书、乘法表、共同整数根和最终过滤的环节均在交付代码中。没有给一般整数分解速度、统一多项式复杂度或全体多项式系统的有限截止承诺。

已完成而无需重复：R81 对旧三角形问题的修复；本参数族的理想等价、全部点、D7 上界与指定关系 D6 下界；上述有限商充分证书及聚焦参考实现。

仍开放：将证书状态与自适应次数逻辑实际接入 POWER 的调用者；设计更一般的基发现/正维分量证书；按具体输入控制精确有理计算成本。参考构造器递增 D 的策略只在已闭合证书和本族范围获得上述结论；未证明当前单项式删除选择器对所有零维理想最终成功。

下一具体动作：在当前 POWER Veronese 调用链接入 `INCOMPLETE_AT_DEGREE`、`FINITE_CERTIFIED`、`EMPTY_CERTIFIED` 的语义，并复用本族回归及原生成元成员关系。正维结论应来自真实分量或维数证书；不得从一次截断失败直接给出。

## 9. 来源与项目对应

- [R81 已修复的换基不变恢复](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/167_BASIS_INVARIANT_MACAULAY_STICKELBERGER_VERONESE_LIPSCHITZ_ZETA16_PROJECTIVE_CONE_FRUSTUM_DICKMAN_HWCD_AND_R880_MONOGRAPH.md)。
- [R82 饱和 Macaulay 专论](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/docs/168_SATURATED_MACAULAY_3D_VERONESE_FROBENIUS_SUBLATTICE_ZETA16_W_DEFLATED_FRUSTUM_CYCLOTOMIC_SUYAMA_BLS_AND_R284LI_R886_MONOGRAPH.md)。
- [R82 被审原函数](https://github.com/awdawmip/power/blob/2937bc216e6ade1645d9581d783b8b1e51587604/src/power/weapons/saturated_macaulay_veronese_frobenius_zeta16_and_cyclotomic_suyama.py)。
- 任务冻结 P023 来源为 `2c94328c0a25abdb4f1dd838fd6b7ca4cbdd2148:docs/P023_PARTIAL_OPERATION_QUOTIENT_SUPPLEMENT_08.en.md`。其“未定义与合法操作须区分”的认识对状态语义有启发；有限部分状态定理本身不代替本返回的无限多项式环商证书证明。
- 本返回使用外部辅助代数坐标，保持与 P000 原生 X6 类型的区分。没有改变原生基础、世界观、任务冻结科学输入或历史成果归属。
