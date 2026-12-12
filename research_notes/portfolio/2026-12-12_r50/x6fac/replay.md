# 从公开小例到可核验表格

本机 Linux x86-64，Xeon Platinum 8573C，G++ 14.2、GMP 6.3、Python 3.12.14 标准库。三段程序只吃 [plan.md](plan.md) 的固定合成表。首轮 3,072 对主测耗时 154.3 秒，另一算法验证 30.9 秒。用一个允许的逻辑核替换下面的 4。由本目录启动，输出放新临时目录。

```sh
set -eu
D="$PWD"
X="$(mktemp -d)"
cd "$X"
taskset -c 4 python3 -BI "$D/cases.py" > inputs.h
taskset -c 4 g++ -std=c++20 -pedantic -Wall -Wextra -O3 -I. "$D/fixed.cc" -lgmpxx -lgmp -o fixed
taskset -c 4 ./fixed > raw
taskset -c 4 python3 -BI "$D/report.py" raw
cmp summary.json "$D/summary.json"
taskset -c 4 python3 -BI "$D/dual.py" > dual.h
taskset -c 4 g++ -std=c++20 -pedantic -Wall -Wextra -O3 -I. "$D/dual.cc" -o dual
taskset -c 4 ./dual > reference
taskset -c 4 python3 -BI "$D/dual.py" raw reference
taskset -c 4 python3 -BI "$D/gaps.py" raw > gaps.json
cmp gaps.json "$D/gaps.json"
taskset -c 4 python3 -BI "$D/profile.py" > profile.json
cmp profile.json "$D/profile.json"
taskset -c 4 python3 -BI "$D/kernel.py" > kernel.json
cmp kernel.json "$D/kernel.json"
```

临时 `timing.json` 只重测，不要求逐字节相同。浮点统计最后一位可能因数学库而变。[summary.json](summary.json) 首项是 [readout.py](readout.py) 全部无时钟记录的 SHA-256。首批 `inputs.h` 与 `reference` 的 SHA-256 分别为 `61d988bdb911e2c79152f54bf19a1502d110e94d55b62fa760725b0a38c27f20` 和 `5d01dce13c56375ba0e75499d86ea36af8ea8a48f053417f7763db96e7438adb`。首批含时钟的原始日志 SHA-256 为 `9944efadfbb794e83d34dc7dbb2dbf2103c2e7143104b4b65e59b11e0c029e2c`，随机器变化，不作为验收值。

## 两条算路

[主测](fixed.cc)的生成表只有公开档、编号、$N$ 和位置对照。将每个系数放在单独 96 位整数槽，平方后每槽至多 $R(N-1)^2<2^{73}$。高低同余项合并后把 64 位溢出位一起折入，按 $2^{64}\bmod N$ 还原。指数从高到低，置位时再按种子平移求和。分圆经 $s=\gcd(d,30)=\operatorname{rad}(d)$ 的八个小多项式和 $\Phi_s(X^{d/s})$ 长除。除独立计时外，命中汇总从 $16b,180,256$ 三个宽度取未被更大层覆盖的根。重复约数必须逐项相等，$4b$ 另从头求幂核对。

[对照](dual.cc)在所有主测完成后才用已知小素数。对 $\ell\in\{p,q\}$、另一素数 $v$，先求 $A=f^{e}$，$e=v\bmod\ell$。由 $fA'=ef'A$，
$$
 k A_k=\sum_{j>0}((e+1)j-k)f_j A_{k-j}.
$$
在 $\ell\mid k$ 时改用多项式系数直接求和，阶乘参数均小于 $\ell$。各约数宽度分别投影 $A(X^\ell)f(X^{\ell^2})^{\lfloor v/\ell\rfloor}$。再独立由低阶因子递推构造 $\Phi_d$。若 $W=(X^d-1)/\Phi_d$，则 $W(F\bmod\Phi_d)=(WF\bmod(X^d-1))$，因为左边次数低于 $d$。先循环乘后由常数项解三角递推即可得余式。以两域的零标志异或计见证，CRT 还原细层后取顺序摘要。

逐例比较全部三族的见证格数、细层的 64 位顺序摘要和 256 上位置计数，一共 $3072\times3\times9=82\,944$ 个宽度槽，含重复宽度的一致性检查。摘要用于找错，未把哈希相同当成逐项数学证明。第二条是同作者不同算法，未声称人员独立。

## 计时和操作

各档主种子，$R=15B/128$，F、D、C 从头计入细层，前一列用过的状态供后一列复用。下表为 512 次进程 CPU 中位微秒。首证列记录至第一个合格 gcd，未命中计整次。操作顺序是 F、按升序真约数、按升序分圆。同期经典两种方法各档均 512 次成功。

| $B$ | F | D | C | C 首证或扫完 | Brent rho | Fermat |
|---:|---:|---:|---:|---:|---:|---:|
|512|85.17|95.58|102.71|100.55|1.14|0.27|
|1024|217.69|241.83|256.33|249.04|1.21|0.29|
|2048|547.27|600.73|629.91|618.94|1.49|0.34|
|4096|1394.36|1511.65|1571.29|1542.57|2.02|0.41|
|8192|3576.85|3828.87|3956.03|3890.40|2.79|0.56|
|16384|9159.08|9725.62|9987.16|9819.30|3.17|0.79|

单核依次轮换五项，包含初始化、内存分配、按宽度求约数与分圆构造、所有扫描和生成候选。排除样本构造、时钟起点前、事后合法性断言、输出日志、第二算路以及验证摘要。分圆的固定小表和候选常数在源码内。主测的内部计时调用和计数器开销未扣除，尤其最短项接近单次时钟分辨成本。Fermat 的平方根使用浮点初值、两向整数校正，根以外每步两次整数乘法。rho 的平方和批积均计一次模乘，退回逐项 gcd 的代价也计入。内存为 $O(R+\sigma(R))$ 个字及一次 GMP 工作区，主测保留各商层以供分圆使用。若只输出候选及见证，只需若干个机器字，审计逐案日志另存。

[机器表](summary.json)各档 `rho/fer.ops` 依次存乘法、gcd、整数根、迭代数，每格为合计、中位、最近秩 95 分位。[时钟表](timing.json)以纳秒存同三统计，种子键 1、2、3 内顺序为 F、D、C、C 首证或扫完。`seeds.ops` 为 512 次合计，依次是 GMP 整体平方、折回槽、种子加法、F 的 gcd、商层加法、D 累积 gcd、分圆加减、C 累积 gcd。主档第一种子为 11,547 次整体平方、2,771,280 槽、1,436,400 次种子加法、122,880 次 F 的 gcd、2,076,672 次商层加法、380,928 次 D 的 gcd、1,291,776 次分圆加减、503,808 次 C 的 gcd。一次宽整数平方与一次机器字模乘成本迥异，故横比用总时钟。主档 rho 平均 130.84 次模乘、7.17 次 gcd，乘法中位 93。

`h` 按九个 `widths` 槽依次列出 F/D/C 成功次数，随后是 0 至 7 的互斥掩码频数（位 0、1、2 各表示细层、真约数、分圆单族有证），最后是三单族见证格数。`pos` 按近、远列出样本量、F 命中次数、见证格数、前 8、前 16、随机 8、随机 16 的命中次数。`gaps.json` 的 `rates` 是 $4h<R$ 次数、两段保证次数、F 实测次数、保证格数和实测格数。
