# 第20轮真实源算术分支：执行与作者核查记录

沿用 EM-DIRECT-E7559A / 既有 Activity；未创建身份、任务或 owner。
只写本轮 arithmetic 目录；没有远程发布。
冻结科学前驱为第19轮 Source
d2fc8b90e253be1a6e9740e826b3bbb4d9fa4ac4。
根会话恢复前驱包后，本分支只读相应定义和证明，没有运行旧 main。

## 1. 新结果及其科学范围

主稿 ROUGH_ALMOST_PRIME_SIGNS_AND_POSITIVE_BLOCK.md 的当前 SHA256：

5a97c1be9f19cf17bd4f7de54b4a6e55e0b939f1fe5796687861eadf76bfe7df

证明对象是同一原核和实际有限除数权的真源相关：

- 平衡半素数与普通素数的所选混合块具有负 \(X/\log X\) 首项；
- 平衡三素数与普通素数的所选混合块具有正 \(X/\log^2X\) 首项；
- 完整普通素数—保留合数块具有
  \(-2(\log2)^2X/3+O(X/\log X)\) 的无条件负首项；
- 普通素数组、合数组内部的非对角各有
  \((\log2)^2X/3+O(X/\log X)\) 首项，三组首项准确抵消；
- 所选子块和完整分组均已用真实有限源费用转移到闭整数正窗。

总 \(C_{\rm good}\) 的所需次多项式上界仍开放。
这里既不以局部三素数正块断言总相关为正，也不以完整混合块负首项
替代全部非对角的上界。

## 2. 本任务能力检查与实际执行

扩展前先在同一主稿第0节预先固定 R=11、W=2、X=32，
真合数165与真素数167的系数、四个原核值和一个严格有理正相关下界。
然后用直接试除的 Möbius 表、公因数计数的 totient 表、
Ramanujan 定义求和与另一条直接除数求和进行独立核对。
首次临时 Python 执行实际结果为 PASS；原预测、方法和输出均保存在主稿第0节。

原第18轮四项失败记录保持原状。当前 R11 PASS 是一个新的、
预先固定实际样例，不把改正后的旧 R7 结果冒充原先通过。

按根会话要求，把同一样例保存为一个统一入口：

python arithmetic/certify_rough_source_blocks.py --output OUTPUT_PATH

该命令从本轮目录运行；也可以从任意目录使用脚本绝对路径。
仅需 Python 标准库，没有前驱程序、网络或外部数据文件依赖。
输出内容与 OUTPUT_PATH 无关，不含时间戳。

本分支实际运行次数：

1. 新预注册 R11 样例的临时独立执行：1次，PASS。
2. 保存生成器首次生成：1次，PASS。
3. 因统一入口要求增加 script_sha256 与 cost 字段，
   对同一保存生成器进行必要的最终绑定生成：1次，PASS。

第3次没有扩大源实例或改变待核算术预测。
根统一重放另按根目录 REPLAY_RESULT.json 的实际记录统计，
不提前计为已经执行。本记录不是旧主程序的重放证书。

## 3. 固定生成器与证书

certify_rough_source_blocks.py 的 SHA256：

830cc863be2a7695dfba59230ec073ef2fb84f0aa3ba75f5bd9a9a37cfa3db27

rough_source_blocks_certificate.json 的 SHA256：

1a19640fb70881b9ace4f3ea687d118bab1e27a2532d9e7a7ec82ff2759d966c

证书包含生成器自身 SHA256，但不将正在排版的解析证明 SHA256 嵌入有限输出；
解析稿与证书的绑定由本记录及根 Source manifest 承担。
证书只验证：

- 一个已预先声明的 R11 真源对实例；
- 11个 Möbius 值、11个由66次公因数比较得到的 totient 值；
- 167对2至12的11项试除；
- 两路原系数、四个原核有理值及严格正相关有理下界；
- 两个因子矩形和 \(1/72\)、\(1/36\) 核下界组合出的有理常数。

每次保存生成的普通素数对数评估、G 查询、零点查询、数值积分、
前驱 main 执行均为0。有限源对含165和167两个实际整数位置；
“一个实例”指这一整个固定参数样例。
证书明确标记 analytic_asymptotics_machine_proved=false：
无界渐近由主稿的证明与作者核查承担，没有伪装成机器证明。

## 4. 已完成的作者交叉核查

### 本稿被核查的范围

根会话已对初稿第1–6节独立核查并报告通过：
实际 \(\lambda\) 截断、统一 \(h_t\) 余项、两类符号、
\(j^j/j!\) 因子、\(K\ge1/(72X)\) 与两项积分下界。
根还独立提出并推导完整 prime–composite 首项；
本作者再独立核对其原核质量、外窗普通质量3/4、点态背景支付、
混合项符号、两组能量首项与闭整数费用，均吻合。
根随后实际复读了本记录绑定的最终 5a97c1be... 版本第6.2节至末段并通过：
P0夹逼、\(\mathcal P/x=-2\log2/3+O(1/\log X)\)、
扩展窗 \(e/x\le20R^2W^2/X^2\)、外窗普通质量3/4、
完整 PC 首项 \(-2qX\)、合数组能量、对角 \(O(\log X)\)、
闭整数 \(O(\log X/X)\) 以及与局部正子块的兼容性均已核查。
剩余所需总预算尚未关闭的范围也已核对。
主稿、脚本和证书现按上述 SHA256 冻结，不再生成或扩算。

finite_tail 对两个已实际读取的版本分别给出作者核查：

- 初稿 SHA 44c5eab75328f366b545790d6ef97fb6d9fc3974530e1fd94394781ab9acd288：
  第2–6节的完整实际源代数、PNT乘积及渐近，结果通过；
- 第6.1节追加版 SHA
  49381770f333f3f55a57ea010f67ffb21071477fbb85fb67dc67db583b59fe9a：
  新增的闭整数双线性费用与量词，结果通过。

记录位于同轮 diagonal/AUTHOR_CROSSCHECK_TRUE_SOURCE_BLOCKS.md。
未读到的新增第6.2节不会自动计入上述已完成范围。
上述核查没有执行生成器、复算数值或查询新的源。

### 本分支核查其它作者稿的范围

本作者只读核查 sampling/POSITIVE_WINDOW_INTEGER_ENERGY_TRANSFER.md
第5–6节的正窗移植、闭整数原核分割和固定家族相关接口，结果通过；
其最终主稿 SHA 为
a88da3dc6f5fdd3d8f30484efeea7c3829d991e183b74221b924f5be733607c6。
没有重审其第2–4节常数或运行程序，记录由 sampling/VALIDATION.md 保存。

本作者定向独立核查 diagonal/DICKMAN_SECOND_ORDER_AND_TRUE_SOURCE_CONSTANTS.md
的第1–7节，结果通过。范围包括 Laurent/Stieltjes 常数、479/900、
低频展开、真实高频乘积、无穷 Fourier 尾及实际源接口。
所读主稿 SHA 为
ab52dc148f9b10ba7ebadda2e8dc5b15814bc82c62eae5e3c943e420150a327f。
完整范围记录在本目录 AUTHOR_CROSSCHECK_DICKMAN_SECOND_ORDER.md，
SHA256 为
ed70bb12555999129eacd3f2bbb01b6cc5b22488fca502711e0c803117361d73。
没有运行其结构证书或重算 Dickman 积分。

所有“通过”均指明确范围的作者交叉核查，不是独立 Formal Review。
