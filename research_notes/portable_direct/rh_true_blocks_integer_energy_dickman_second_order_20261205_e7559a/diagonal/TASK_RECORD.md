# 第20轮：素数轮积损失的下一阶修正

日期：2026-12-05（UTC）。作者分支：finite_tail / diagonal。
沿用同一身份和 Activity，不新注册，不远程写入。
冻结科学前驱：第19轮 Source d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。
只在本轮目录写入；不运行旧主程序。

## 扩展前固定的新最小预测

取 W=30，独立除数 T、U 的准确概率为
\(\Pr(T=t)=\varphi(30)/(30\varphi(t))\)。
令 \(Z=\log T-\log U\)，以
\(x=\log2,y=\log3,z=\log5\) 表示形式多项式。
在执行验证前，固定预测

\[
\kappa_4(Z)=\mathbb E Z^4-3(\mathbb E Z^2)^2
=-\frac14x^4-\frac4{27}y^4+\frac8{625}z^4.
\]

验证直接枚举64个原除数有序对，分别计算二阶、四阶矩，
再作多项式相减；不以逐素数累积量公式生成被比较值。
这核查下一阶特征函数展开所用的实际1/p权、低素数的负累积量和交叉项抵消。
状态：PASS_EXACT_RATIONAL。全部64个有序除数对的两阶矩经1344次有理系数更新、
36次乘积系数更新后，准确得到预测；全部混合四阶累积量系数为零。
记录见 minimal_cumulant_probe.json；没有新增素数对数或普通素数 G 查询。

## 本轮完成的实质推进

原实际 \(1/p\) 除数模型给
\[
b_\infty(W(z))=c_D\log z-\frac{a_D}{\log z}
+O\!\left(\frac{\log\log z}{\log^2z}\right),
\qquad a_D>479/7200.
\]
常数项为0，首个非零修正严格为负。证明包括低频相对展开、实际有限乘积
的中高频界及完整 Fourier 尾，未依赖素数相位等分布。
它进一步确定 \(R=\lfloor X^{3/4}\rfloor,\ z=\log X/80\) 下真实
对角与已移除合数块的两个此前未展开常数项，并保留 \(1/\log\log X\) 修正。
完整证明见 DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md。

## 完成状态与准确成本

唯一新结构入口已执行一次，状态 PASS_EXACT_RATIONAL。
先前直接小检查与入口内复核合计256次对的矩计算、2688次有理矩系数更新、
72次乘积系数更新。主入口核验三个固定前驱文件；其余读取与作者复核按
VALIDATION.md 所列实际范围记录。
旧主程序、Dickman 积分、新素数对数、G 和零点查询均为0。

exception_arithmetic 对当前主稿完整定向作者核查通过；父级另核查主链通过。
新来源为 NIST DLMF §25.2 的标准 Laurent/Stieltjes/Euler 约定。
Axler 和 Dickman 固定输入复用已恢复且核验的第19轮文件。
来源、字节绑定、执行成本与反向作者核查另见本目录相应记录。
所有结论仍为已声明范围的作者研究结果，没有新增正式 Result 或 Formal Review。
