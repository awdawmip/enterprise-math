# R75 公开辅助乘积与完整相容性分解

Progress-Event-ID: `POWER-R75-PUBLIC-BILINEAR-CONSISTENCY-20261201`
Researcher-ID: `EM-DIRECT-FCB02A`
Mode: `TASK_RESEARCH`
Research-Activity-ID: `RA-A961EC29A79C28177BCEE152`
Research-Activity-Path: `research_activity_records/RA-A961EC29A79C28177BCEE152.json`
Scientific input: POWER `398d2aa31efd8d8ee32bd139f6d5ca89524f4698`.
Published implementation and evidence: POWER main commit `f776a8316c6278dbee56611029de5785cbf4be99`.

## 完成的科学单元

本轮将 R75 的真实公开辅助乘积接口接入上一轮完整 monic 二次相容性算法。公开输入为 N1、N2、M_k、每个乘积的六个仿射权重及 q_bit_bound；不传入因子、beta 或目标点。源模型 M_k=(beta_1*p1+La(q1,q2))*(beta_2*p1+Lb(q1,q2)) 给出 f_k=La*Lb-M_k 在模 p1 的公共点 (q1,q2)。生成器使用合成秘密因子制造这些公开观察，本轮未解决从裸 N1、N2 构造观察。

1. 将公开系数写成 F=B(1,x,y)^T+Q(x²,xy,y²)^T。模 N1 的三列单位消元保持整个生成理想；非零非单位枢轴给出真 gcd 因子。三个单位枢轴给出完整 monic 表和全部仿射剩余关系。低于三阶返回当前方法的秩不足状态。
2. 令 E 的基为 1,x,y，以完整表定义 T_x,T_y。W 为交换子像和全部仿射种子的最小乘法不变闭包。精确同构 E/W ≅ (Z/N1)[x,y]/(全部原公开 f_k) 在任意交换系数环成立。自然映射消去种子及其后果；反向由交换的诱导算子和循环向量构造，因此证明双向包含并保留幂零长度。
3. 单位闭包消元或者得到因子，或者证明整个商自由；不同素数纤维的维数差因而强制分解。公共点给出非零 p1 纤维，q1 纤维若为单位理想则维数为零。满 Q 秩本身不足以保证维数差。维数差也是充分条件而非算法发现因子的必要条件。
4. N1 分解后，对两个候选 d 置 x=N1/d，使原公开式成为 A_k*y²+B_k*y+C_k。单行或两行消去 y²产生单位系数一次式时可解余数；当前分支要求 X=2^q_bit_bound≤d，再核验严格盒界、N2 整除和全部原式。成功输出两因子对；条件不够保留 N1_FACTORED_ONLY。完整二元商维数为 1 是充分条件，当前恢复并不要求它。

对 s 个观察，二次归一化及 n=2 的闭包阶段使用 O(s) 次模运算，成对恢复最坏 O(s²)。不调用旧 LLL，不使用小根范数门槛产生整数消失关系。这里的复杂度以实际已给出的辅助观察为输入。

## 可复算结果与负例

| 数据组 | 数量 | 完整纤维维数 | 输出 |
|---|---:|---|---|
| 原 R75 s=4 | 12 | (1,0) | 12 双分解 |
| 原 R75 s=3 | 12 | (1,0) | 12 双分解 |
| 原 R75 s=2 | 12 | 11 个 (4,4)，1 个 (3,3) | 12 二次块秩不足 |
| 新边界 s=3/4，q_bits=96/112/120/127 | 8 | (1,0) | 8 双分解 |
| 新边界 s=3/4，q_bits=128 | 2 | (1,0) | 2 仅 N1 分解 |

46 个样本、92 次独立原始理想 Gröbner 纤维计算；全部公开证书、规范化系数与调用后读取 oracle 的因子/点比较通过。原 36 例保留源 audit 的实际 grid/循环和 r73-civ2 种子；新 10 例单列，未混入原样本。34 个满二次秩样本各接受 2 个单位步骤，s=3/s=4 分别处理 5/4 个向量。

q_bits=128 的两个 N1 已正确分解；仅因 X 大于候选模数而未进入当前唯一提升分支。这不是 N2 无法恢复的定理，甚至两例的实际 q2 仍小于 p1；未提供给求解器的 oracle 信息不用于满足其公开条件。后续可以研究有限同余提升与逐候选验证。

另构造三个正权重、真实素数辅助乘积控制：(a) Q 满秩但完整商自由秩 2；(b) 增加第四条仿射剩余关系及其乘法后果使纤维变 (1,0)，丢掉该关系就不能触发本例分解；(c) N1 已分解但特化 gcd=(y−7)(y−8)，两个盒内根使当前线性分支保留部分成功。第三例纤维同为 2，依然出现非单位枢轴。

55 项相关单元测试通过。仿射扩展另用 9 个固定表、18 次素域维数对照和 2 个双向包含负例复核。未运行或声称通过整仓测试。代数审阅、源码样本研究和生产实现由本轮不同代理分别完成；这是贡献者复核与计算证据，不是形式化验证或正式项目审查接纳。

## 不可变材料入口

- [中文进展与结论](https://github.com/awdawmip/power/blob/f776a8316c6278dbee56611029de5785cbf4be99/docs/public_bilinear_progress_20261201.md)
- [完整代数证明、控制例及审阅](https://github.com/awdawmip/power/blob/f776a8316c6278dbee56611029de5785cbf4be99/docs/public_bilinear_algebra.md)
- [适配器实现](https://github.com/awdawmip/power/blob/f776a8316c6278dbee56611029de5785cbf4be99/src/power/weapons/public_bilinear_consistency.py)
- [原样本、边界样本与复算说明](https://github.com/awdawmip/power/blob/f776a8316c6278dbee56611029de5785cbf4be99/docs/r75_public_products_study/README.md)
- [精确验证汇总](https://github.com/awdawmip/power/blob/f776a8316c6278dbee56611029de5785cbf4be99/docs/public_bilinear_validation.json)

公开代码 25 个本轮文件已经在 POWER main 发布，回读逐个 Git blob 与本地提交材料一致。源模型的辅助乘积位数也按实测保留：原 108 个 M_k 为 509/510/511/512 bit，计 3/35/48/22；N1、N2 均为 256 bit。

## 项目语义与下一前沿

这是外部辅助多项式代数研究，遵循 P000、心跳世界与关系残差保留的类型边界；未将二变量辅助公式解释为原生平面或完整 X6 切片。额外仿射关系必须保留的精确同构，给出了本模型中可接受压缩的具体证明。

本笔记为本 Researcher 自己的 noncanonical 研究持久化；不领取旧低余维 Task，不改变任何 Task/CLAIM/Result/Review 或 Foundation 状态。Activity 只记录这份实际 Source 产物与其读回依据。

下一单元：保留两个二次根及盒内有限同余提升，并以 N2 整除逐候选核验；随后研究仅有两条观察时完整有限代数中的非单位结构。更上游的观察获取成本仍待独立解决。
