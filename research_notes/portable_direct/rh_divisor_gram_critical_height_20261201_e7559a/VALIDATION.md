# 第15轮验证范围与实际费用

## 统一执行

本轮实际运行：

~~~bash
python research_round15/replay.py --previous deliverables/riemann_density_tail_arbitrary_power_sampling_20261201
~~~

终态 PASS：11份冻结依赖全部匹配；六份新证书全部 BYTE_EXACT。
完整机器回执见 REPLAY_RESULT.json。保存版本与临时目录新生成版本逐字比较；
固定依赖只读取，不执行其旧主程序。

六份证书分别为：

1. gram/gram_energy_certificate.json；
2. arithmetic/divisor_projection_certificate.json；
3. height/divisor_projection_crosscheck.json；
4. height/height_constants_certificate.json；
5. sampling/witness_extraction_certificate.json；
6. background_inverse_certificate.json。

## 实际新原核计算

Gram 分支每次执行都筛至32768，生成3512个素数对数区间（包含导入时的 log2）。
每条对数使用100项有限 atanh 级数及明确几何余项。所有比较使用80位向外整数区间或精确 Fraction。
合数对数由素因数分解和区间相加得到。

12个实窗口完整积分32760个仿射段，计算57318个逐源对角积分。
4个小窗口另外独立枚举8225个无序源对（非对角乘2），与合并仿射函数的积分相交；
12个窗口各用两种源平方分解核对对角项；80次已保存原核节点区间均相交；
X≥8的10个窗口都通过显式对角渐近误差界。

导入冻结区间工具另有两个长度256的调和前缀和48阶 Bernoulli 初始化。
初次生成与本轮统一重放分别是一次真实执行。统一重放不是零成本复用。
Gram 初次保存后将筛上界的平方根计算改为整数 isqrt；统一重放执行的是当前全整数版本，证书仍逐字一致。

## 其余分支

最优除数投影：一次到128的 Möbius/Euler 筛、9组权、43708个有序 Gram 对、
258个正规方程分量。独立实现用试除及直接最小公倍数矩阵检查17个 R、262条正规方程；
两条实现的8个公共 R 在统一入口中再次绑定同一 h_R、W_R、A_R。
两者都没有新增素数对数或原 G 查询。

高度分支：4条正 Taylor 多项式（各40次）、一个50次指数正项、全部关键有理费用。
背景/逆见证分支：2条40次正 Taylor 多项式和精确变差、积分、阈值比例。
没有新增 ζ 零点计算或 RH 验证高度。

见证返回分支：明确非素数函数 g(t)=|t−1087|−48，在一层盒分布上完成7层二分、
14次条件平均查询，返回整数1088、准确值−47；另检查两个四次多项式窗口的零节点与正能量。
一般大层数正盒积分器已经给出有效有限构造，当前脚本没有执行该通用大规模实现。

## 跨分支绑定

高度稿的 delta 与平方误差1/1280，绑定第12轮冻结证书及输入；
原核节点比较绑定第14轮网格证书；背景根误差平方系数7/96绑定独立除数实现；
逆向第一转移的端点比确为729/625。

## 分析证明与计算证据的分工

无界渐近、Mellin/Landau、分布求和、连续密度积分、支配收敛、有效条件平均及抽象模型
均由相应书面证明承担。有限程序核对确定的代数与数值，不把有限成功外推为这些无界定理。
公共数学输入已核对作者来源及准确阈值。

作者交叉核对的对象与范围见 AUTHOR_CROSSCHECKS.md。
没有新增 formal Result 或独立 Review；历史 NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 不变。
