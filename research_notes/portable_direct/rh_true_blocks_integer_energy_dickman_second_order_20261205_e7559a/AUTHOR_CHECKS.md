# 第20轮作者核查与证据范围

日期：2026-12-05，Asia/Hong_Kong。
四个研究者使用共同父目标与冻结输入；以下都是作者团队定向核查，
不是项目正式独立 Review，也没有新增正式 Result。

## 1. 根稿：硬窗口与累计单侧能量

实际主稿 SHA256：
c071e37e17c6e15877ef08b3a09e978fb98a0c2fd203626c8332a0a82f2cb757。

root 推导；sparse_sampling 对第1–4节独立重推并实际读取最终稿。
核查单源折点排他性、分布导数原子、单侧平方过零、32/3总变差、
4/3梯形费、3000/X、累计6000及12000/B、
一般闭整数半端点和实际F/B端点费用，以及3r+2w≤2的闭边界。
建议补齐第4节整数X≥3594642、W平方自由，已采纳。
第5节只被该核查者读取，未由其重算；其有限计算由根及统一入口承担。
记录：sampling/AUTHOR_CROSSCHECK_HARD_WINDOWS.md。

## 2. 真源合数子块和全普通素数—合数块

实际主稿 SHA256：
5a97c1be9f19cf17bd4f7de54b4a6e55e0b939f1fe5796687861eadf76bfe7df。

exception_arithmetic 推导具体两个子块与统一h_t误差。
finite_tail 实际审读较早两个固定版本的第0–6.1节：
真实λ截断、无序多素因子计数、j^j/j!、核1/72、
正负主系数和闭整数费用。其记录明确不覆盖后来新增的第6.2节。

root 实际通读原子块证明，并提出全pc块的分组推导；
exception_arithmetic 独立核系数后写入第6.2节。
root 随后实际复读最终5a97c1be版本的第6.2节及末段，确认
P0夹逼、P/x主幅、扩展窗的20R²W²/X²费用、χ普通质量3/4、
全pc负首项、三个非对角X首项相消，以及闭整数O(logX/X)。
没有将局部正块的量级误写成总Cgood的符号。

记录：arithmetic/VALIDATION_AND_AUTHOR_CHECKS.md；
diagonal/AUTHOR_CROSSCHECK_TRUE_SOURCE_BLOCKS.md保留其实际旧版本和范围。

## 3. Dickman下一阶与真实源常数项

实际主稿 SHA256：
ab52dc148f9b10ba7ebadda2e8dc5b15814bc82c62eae5e3c943e420150a327f。

finite_tail 推导；exception_arithmetic 定向检查第1–7节，
包括K的Euler/Stieltjes符号、严格479/900下界、低频取对数合法性、
均匀相对余量、中高频开下端边界、L³之外的完整尾，以及真实源费用。
root 独立审读该主链，重新打开NIST DLMF核查γ1约定与Euler乘积，
并对照冻结第18轮式(8.3)核对Dgood常数。

本稿不使用新算的Dickman积分或新超越常数小数。
高频和低频估计为书面渐近证明；粗常数没有数值认证最终起点。
记录：arithmetic/AUTHOR_CROSSCHECK_DICKMAN_SECOND_ORDER.md；
diagonal/VALIDATION.md及SOURCE_NOTES.md。

## 4. 正窗完整双线性整数转移

实际主稿 SHA256：
a88da3dc6f5fdd3d8f30484efeea7c3829d991e183b74221b924f5be733607c6。

sparse_sampling 推导；finite_tail检查第1–4.3节的219总变差、
Bernoulli方向、分数原子、五中心31/2与r0<r1量词。
root另核219、两个单侧平方和源平方支付。
exception_arithmetic检查第5–6节与前驱230/250、260/150费用的实际转接。

五处多项公式的文字漏加号经root指出后已修正；不涉及数值改变，
没有因此再运行生成器。分支记录保留最初log1024与10log2的结构等号
失败、准确差式化简以及后续有限分数相位样例的真实执行顺序。
记录：sampling/VALIDATION.md与diagonal/AUTHOR_CROSSCHECK_POSITIVE_WINDOW_TRANSFER.md。

## 5. 统一有限复算及成本

root只执行一次本轮统一入口。四类新输出均BYTE_EXACT，
12份冻结前驱文件SHA256准确一致。每个当前生成器与保存证书绑定；
四份主证明当前字节也写入REPLAY_RESULT.json。

根样例在统一入口内增加同一固定输入的两个Peano恒等式核对；
没有扩充新输入。一次统一入口共23次符号定积分，
其中根6次、正窗17次。其他新计算为有限有理数、直接试除或公因数运算。
实际源例、64有序除数对与费用常数的具体覆盖见REPLAY_RESULT.json。

旧主程序、新G值、完整普通素数前缀筛、新认证素数对数、
Dickman常数积分重算、零点查询均为0。
分析定理按完整证明评估；有限样例不承担无界定理的穷尽证明。

历史正式失败NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED保持原状态。
本轮科学Source、Activity关联和全局进展写回各使用真实不可变回执。
