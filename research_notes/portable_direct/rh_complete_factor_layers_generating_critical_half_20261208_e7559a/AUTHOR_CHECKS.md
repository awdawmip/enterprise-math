# 本轮实际作者核对

本轮为同一作者团队内的证明与计算核对。各分支共享科学前驱及部分推导，
因此没有将这些核对登记为 independent Review 或形式验证。

## root 对分支的实读核对

root 完整阅读了以下材料及相应生成脚本：

1. `arithmetic/COMPLETE_TRIPRIME_COEFFICIENT.md`：检查有序单纯形的负主权、
   截面系数1/2、两个发散项的相消、由端点确定的 −zeta(2) 常数、atanh换元、
   真实余层的有限相减，以及三个不相交配对组下界。NIST25.6.8 原文另行打开。
2. `generating/COMPLETE_LAYER_GENERATING_FUNCTION.md`：检查固定阶双Laplace
   的齐次归一化、Fubini绝对支付、部分分式、Taylor系数唯一性、两个交叠
   半平面的整延拓、增长界和Cauchy尾。新增敏感度公式直接由对r微分后
   展开两个指数差得到；没有把固定层素数极限与无限层求和交换。
3. `critical/TRUE_LOCAL_INVERSION.md`：检查局部逆卷积支持、y<1的误差延拓、
   两个准确局部矩、正号 log(p)/p 和全部逆级数尾。
4. `critical/CRITICAL_HALF_COMPLETE_TRIPRIMES.md`：检查临界 O(1) 逐源界、
   除数壳层计数、好点活跃子集、完整中心/外部区域、重复因子及小因子端费用；
   独立核对中心密度 pi^2/12、Jacobian、混合系数与73/4整数转移的适用对象。
5. `shifted/SHIFTED_CRITICAL_CUTOFF_AND_RESIDUAL_VARIANCE.md`：检查有界xi族的
   每项误差常数、源质量及权族BV一致性。root先独立推得M0,M1,M2，分支
   用不同的分段单项式算法确认；检查xi*、平方完成、最小能量及有界移动xi的
   liminf量词。下界属于完整三因子层，不被转作全部F或原G的能量下界。

上述核对没有发现需要修改的数学结论。一次必要的文字澄清由生成函数作者
提出并由critical作者采纳：73/4是双线性配对的转移常数，双向混合项的
显式常数为其两倍；所使用的误差阶没有变化。

## 同组具体核对记录

- arithmetic 作者核对 root 主证明，记录在 `arithmetic/AUTHOR_CHECK_ROOT.md`。
- generating 作者独立核对三因子积分，记录在 `generating/AUTHOR_CHECK_TRIPRIME.md`。
- generating 作者核对完整临界证明，记录在 `generating/AUTHOR_CHECK_CRITICAL_HALF.md`。
- critical 作者核对生成函数的识别、整延拓与合法极限，记录在
  `critical/AUTHOR_CHECK_GENERATING.md`。其记录保留实际读到的版本；root
  另核对了最终新增的敏感度段落。

各条记录的具体读稿版本按其自身摘要保留，后续排版或已说明的推论补充不被
冒充为此前已阅读的内容。最终发布字节由SOURCE_MANIFEST统一绑定。

## 新计算及其覆盖

统一入口实际执行一次，验证六份冻结输入，运行五个新生成器，六份新JSON
全部 BYTE_EXACT；详见REPLAY_RESULT。原新切片的事前预期分别在各TASK_RECORD。
有理计算检查明确有限的几何、卷积、窗矩及常数区间；完整无限参数结论依赖
上述数学证明。历史数值证据沿原版本保存，未重跑旧主程序。
