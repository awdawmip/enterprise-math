# R6　从六个局部常数到三项，再到任意点数的精确阈值

[母题分配图](../../../../research_controls/mother_problem_allocation_map.json) 零基第 31 组 `MP-R6-BFIXODD32`。2026-12-13，知情可移植作者研究，归属 `EM-DVR-3EFD0A`。沿用 `EM-DIRECT-780BBE` 公开的 Stage46 数学对象与 PREFIX 编号。文内“盒”指由解析系数的独立闭区间组成的辅助参数集合。

## 结论和阅读顺序

1. [占用系数的三个恒等式](modes.md)解决 [PREFIX-1107 末节](../../../portable_direct/2026-11-26_r6_prefix1107_signed_density_jet.md) 留下的二次支问题。在 [1095](../../../portable_direct/2026-11-26_r6_prefix1095_certified_lower_edge.md) 的规范下，$c_2=0,\ C_{h1}=c_0/5,\ C_{h2}=c_0/60$。原九分量读出化为五项。
2. [极小多项式和局部积分](anchor.md)给出任意精度供给。次数 $n$ 时，远端一致抑制的最佳值为 $2(5/7)^n/(1+(5/7)^{2n})$。用同一个多项式作六次测试，所有六个系数的误差为 $O(n^9(5/7)^n)$，位成本为多项式。该计算保留六个自由系数，以便从数值上交叉检查第一项。
3. [点值证书](point.md)实际取 $n=8000$，七轮区间 Newton 后，首根 $t_*$ 与 $\rho,c,d$ 分别落在两个相邻的 $10^{-1050}$ 格点间。这里直接计算真根处的导数比，另核对仿射桥的截距公式。
4. [整数窗](integer.md)给出所有 $10^8\le m<M$ 的全局末负整数公式。$M\simeq1.5528875868\cdot10^{525}$，是此盒首次允许 $f(M)=\rho M+c+d/M$ 恰为整数的位置。整段只检查 19382 个候选对。$m^2|f(m)-j|$ 的唯一最小位置与盒中参数无关。
5. [线性约化与三点界](pairs.md)证明 $L\ge10^{1060}$ 时 $[L,2L)$ 内的近点最小可能间距约 $8.44552439487\cdot10^{699}$，并给出首个允许三点及首个允许平方根间距的加倍窗。
6. [任意多点的精确判据](many.md)对每个整数 $k\ge3$ 和每个实 $L\ge10^8$ 判定是否允许 $k$ 点同时命中。只检验最短整数线上末尾连续 $k$ 点的两个端点和右中点。每个 $k$ 的精确临界起点是半整数或整数。例子包括 $k=10^{128}$。起点 $L=10^{1400}$ 时，盒内最大可能点数恰为 963。

后三项的“允许”表示存在同一盒内参数满足对应不等式。排除结论适用于盒中的每一个参数，见证只说明该独立盒的分辨极限。[本轮此前的 1228 模型](../r6/README.md)回答固定仿射网格的最小分母，本文改从源矩提高精度，旧网格的最优值与稳定性仍成立。

## 复算入口

本目录，保留所有断言。实测 Python 3.12.14，64 位 long，g++ 14.2，需 GMP、GMP C++ 开发库来重生第一步。其余均为 Python 标准库。完整重算依次进行，成功时前七项没有差异。

```bash
set -eo pipefail
python3 -BI -S raw.py | cmp - raw.json
python3 -BI -S jet.py | cmp - parameters.json
python3 -BI -S modes.py | cmp - modes.json
python3 -BI -S window.py | cmp - window.json
python3 -BI -S relations.py | cmp - relations.json
python3 -BI -S relations.py --derive | cmp - relations.json
python3 -BI -S many.py | cmp - many.json
python3 -BI -S many.py --count 1e1400
python3 -BI -S many.py --edge 3
```

- [raw.py](raw.py) 核对 [1206 源矩](../../../portable_direct/2026-11-30_r6_prefix1206_moment.cpp) 的 SHA-256，在临时目录拼接 [kernel.cpp](kernel.cpp)、编译运行并用小阶独立矩式对照。原矩程序会检查高阶整除。主输出 [raw.json](raw.json) 是六个测试和五个积分起始数据。
- [jet.py](jet.py) 核对 [公开递推](../r6/data.json) 的全文件与递推部分哈希。该文件随提交 `4dee27cb6eb8f9f51c4c8678831b12533573be48` 所在的公开恢复工作可查，符号来源见[重建说明](../r6/reconstruction.md)。对旧 8800 区间只作末尾包含性对照。主输出 [parameters.json](parameters.json) 亦含每轮根导数、半径、主元和尾项诊断。
- [modes.py](modes.py) 用未分组的六元联合占用重算低阶关系。[window.py](window.py)、[relations.py](relations.py)、[many.py](many.py) 依次重放后半部分。`relations.py` 默认验给定整数基并穷举，`--derive` 从单位阵重新求基。`many.py --count` 接受不小于 $10^{1060}$ 的有理数或十进制科学计数法，`--edge` 接受 $k\ge3$，返回须严格越过的临界起点。很大的十进制输入输出应留意 Python 解释器的整数转换长度。
- 本次生成执行了 `raw.py` 及带阶段计时的同一 `jet.details` 入口，分别约 12、22 个单核 CPU 秒。后五个校验已逐份再生比对。重算时可先从 `modes.py` 往下做数秒的算术核查，再按需重算高精度来源。执行时间随环境而变。

## 继承条件与待判事项

固定 P000 V5 `f42f2906d77f24085c123f3ccfe9667d41caa96d`。Stage46 X6 图表 $O$，入向 $-e_1$，逆转为有符号权 $-5$ 且相位覆盖 $5q$，其余权一，下一入向 $-d$。双向阻断 $\{O,e_1\}$，不重新归一化，恰两次负步。继承原联合载体的六轴 Cell 相等、端口、相位、符号及有序分支重数。辅助径向变量和整系数多项式均用于读出，未赋予原生坐标或时间含义。

原观测对应、1095 的局部展开身份与首根隔离、[1096 的二阶边界参数](../../../portable_direct/2026-11-26_r6_prefix1096_second_order_last_negative_edge.md)、1097 的单调锥和 1107 的符号带均为继承条件。无需把历史 8400、8800 的进程退出或锚精度当作本次数值供给的前提。没有重跑原生传播，没有独立审查、登记、接纳或状态改变。

下一步须区分真实固定参数与可随窗选取的盒内见证。可在真根及截距上利用同时逼近的方向和曲率关系，或对即将判别的窗按需提高源矩阶数。这里没有证明真参数的所有尺度分离、排除真零或解决母题 $B_{\mathrm{fix,odd}}(32)$。
