# R46 原文核查

检索截止为 2026 年 12 月 5 日。对本轮四个方向，最影响归并的是非交换词。冻结论文已给出迭代积分的独立性、消失阶估计和仿射分支程序的矩阵命中推论。长度为 \(N\) 的二元词的二次维数上界可从该预印本直接推出。

## OAI116：两个固定矩阵与所有单位三角矩阵

OpenAI 于 2026 年 9 月 24 日署期的原稿在特征零情形给出如下矩阵表示推论。若一个非交换多项式的系数由 \(m\) 状态严格上三角线性表示给出，则以 \(n\) 为字母数，维数 \(d=(n-1)\binom m2+m\) 的指定矩阵足以检出任一非零多项式。该推论涵盖仿射线性边标的无环分支程序。比较两个不同的长度 \(N\ge1\) 词时，各建一条长 \(N\) 链，每条边标 \(1+x_i\)，合并起点和终点，其中一支首边取负。最高次项为两不同词之差，故多项式非零。此表示有 \(2N\) 个顶点，二元固定字母时得 \(d\le N(2N+1)\)。对于一般的互异非零有理参数 \(a,b\)，两个核 \(a/(1+az),b/(1+bz)\) 在两个不同点有简单极点。原稿中的绕极点独立性论证和分母次数估计同样适用。这是对原稿的特化与参数替换。[冻结原稿的表示推论](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/construction.tex) · [原稿的单圈与乘积证明](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/iterated-integrals.tex)

Chen（1977）§1.6 式 (1.6.1) 对首尾相接的路径将长度 \(r\) 的积分分成 \(r+1\) 项，每项是前一路径的前缀积分乘后一路径的后缀积分。冻结原稿已用该乘法与绕各极点的一圈取得最高词的分离。Moura（2003）给出有理微分系统解在普通点的线性输出接触阶估计。对 \(G'=(P/q)G\)、\(q(0)\ne0\)、\(\deg q=n,\deg P\le n-1\)，非零标量输出 \(uGv\) 的阶至多 \((n-1)\binom m2+m-1\)。二元情形在复射影直线上至多有三个简单极点，包括无穷远。冻结原稿另给出了特征零形式幂级数的证明。[Chen 原文，第 843 页](https://www.ams.org/bull/1977-83-05/S0002-9904-1977-14320-6/S0002-9904-1977-14320-6.pdf#page=13) · [Moura 对一般原定理的重述，§2 定理 1](https://arxiv.org/pdf/math/0312323#page=3) · [冻结原稿的消失阶证明](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/multiplicity.tex)

Johnson、Fenner（2019）定理 3.1 完整刻画了正词在交换半环 \(S\) 的单位上三角矩阵幺半群 \(U_d(S)\) 上的恒等式。对每个长度至多 \(d-1\) 的非空散布子词，两个词的出现次数映入 \(S\) 后都相等，当且仅当**所有**矩阵赋值给出同一乘积。\(S=\mathbb Q\) 时保留通常的整数次数。出现次数相等可直接推出项目固定矩阵上的碰撞；出现次数不同只保证存在某个区分赋值，原文证明会按子词构造该赋值。近期 Golafshan、Rigo、Whiteland 对广义 Thue–Morse 词的因子给出了 \(k\)-二项复杂度的显式公式，及 \(m\) 字母时的最终周期 \(m^k\)。其计数对象是该无限词的等长因子；固定矩阵的全部二元词碰撞另需检验。[Johnson–Fenner 定理 3.1](https://link.springer.com/article/10.1007/s00233-019-09996-x#Sec3) · [广义 Thue–Morse 原稿](https://arxiv.org/abs/2412.18425) · [期刊版本](https://doi.org/10.1016/j.jcta.2025.106152)

## 短词自动机的辨识

Lee、Yannakakis（1994）问的是已知确定性有限状态机从哪个未知状态启动，实验者逐个送入输入符号并观察输出。他们证明预定区分串的存在性判定是 PSPACE 完全的；自适应区分串若存在，有长度至多 \(n(n-1)/2\) 的构造。本轮 Family129 固定整个词，通过未知的那一条转移形成候选。每次实验重新指定接受状态集合 \(F\)，观察完整证书包。因而应按原包对候选分组，比较固定掩码组和自适应实验深度。旧定理的 \(n\) 是机器状态数，不能直接代成此处的 \(3s+1\) 个候选。[Lee–Yannakakis 原论文](https://doi.org/10.1109/12.272431)

Vaandrager、Melse（CONCUR 2025，8 月 18 日）把故障域限制为每个实现状态都能由访问集 \(A\) 中的串再接至多 \(k\) 个输入到达的 Mealy 机。定理 4.9 和推论 4.10 要求观察树的基大小等于规格状态数、相应层完整、第 \(k\) 层已辨识，并满足候选集相同或状态可区分的条件。定理 4.16 则在一棵 \(L\) 节点的既定观察树中用 \(\Theta(L^2)\) 判定所有状态对能否区分。可借鉴的是逐对验证完整性；该复杂度衡量检查一棵已给出的树，未决定本轮最短词或掩码树深度。[会议原文，第 4.4 节](https://drops.dagstuhl.de/storage/00lipics/lipics-vol348-concur2025/html/LIPIcs.CONCUR.2025.34/LIPIcs.CONCUR.2025.34.html)

## 素数幂上的平方根与自然分层

设 \(p\) 为奇素数、\(h\ge1\)。取 \(D\bmod p^h\)。当 \(D=0\)，平方根数恰为 \(p^{\lfloor h/2\rfloor}\)。当 \(v_p(D)=t<h\) 为奇数时无根。若 \(t=2s<h\)，写 \(D=p^{2s}u\)，其中 \(p\nmid u\)。单位 \(u\) 在模 \(p\) 为非平方时无根，为平方时恰有 \(2p^s\) 个根。证明是把根写成 \(p^s y\)，模 \(p^{h-2s}\) 的两个单位根因导数 \(2y\) 可逆逐层唯一提升，再各自自由提升 \(p^s\) 次。独立质因子间用中国剩余定理相乘。例如在 \(M=225^e\) 且 \(s_3,s_5<J<e\) 的非奇异部分，整格根数至多 \(4\cdot15^{J-1}\)。这个公式可在已控制差值赋值时估计同一观察格里的类对数。Cheng、Gao、Rojas、Wan 的原论文还研究一般一元整系数多项式在模 \(p^t\) 的计根算法，给出固定 \(t\)、系数绝对值小于 \(p^t\) 的确定性多项式时间界。[一般计根原论文](https://www.math.uci.edu/~dwan/rootcount.pdf#page=1) · [单位根提升的原论文说明](https://doi.org/10.1080/00029890.2022.2005408)

估计近端质数对损失时，对每个素数 \(p\) 在长 \(Y=O(\sqrt X)\) 的窗中限制另一个素数 \(q\equiv p\bmod \ell^J\)。Montgomery–Vaughan 定理 2 适用于 \((p,\ell^J)=1\) 且 \(Y>\ell^J\)，给出 \(2Y/(\varphi(\ell^J)\log(Y/\ell^J))\) 的统一上界。选定 \(J\) 再令 \(X\) 增大时，可用它控制被舍弃的对数。它不要求预先指定的剩余类含有足够多素数。2024 年发表的模平方根分布论文研究 \(x^2\equiv\lambda p\) 的解在区间中的偏差，右边 \(p\) 为素数；此处碰撞纤维的右边是由两类的和与积确定的判别式，局部重数由上述分情形公式直接决定。[Montgomery–Vaughan 原论文，第 121 页](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3) · [2024 年模平方根分布原文](https://doi.org/10.1007/s00209-024-03436-5)

## OAI028：共同平移与固定半径

2026 年 9 月 26 日的《Bounded-Step Walks on Gaussian Primes》给出所有有限欧氏步长 \(D\) 下、所有起点的连通分量统一有限上界 \(B_D\)，包含坐标轴上的高斯素数。其有限筛定理对每个 \(D\ge1\) 选择一组有限的分裂有理素数，排除两个共轭素理想的零类后，余下周期集不再含无穷自避有界步长路径。原文给出的 \(B_D\) 非显式，具体半径下的完整连通分量和临界合并仍可作为有限证书。Stumpenhusen 的 2024 年版本已由作者撤回，理由是护城河宽度计算错误。[冻结原稿的两个定理](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/build/main.tex) · [2024 撤回记录](https://arxiv.org/abs/2401.08441)

给定有限图形 \(S\subset\mathbb Z[i]\) 与互异高斯素理想 \(\mathfrak p\)，要让同一个平移 \(t+S\) 全部通过筛，在每个 \(\mathfrak p\) 上须避开 \(-S\bmod\mathfrak p\)。中国剩余定理给出精确的可用平移类数 \(\prod_{\mathfrak p}(N\mathfrak p-|S\bmod\mathfrak p|)\)。它只判定通过这些理想的筛；某顶点恰为筛素元的伴随元时，须另计这种实际素点。Tao 的配置定理允许随图形选择非零整数伸缩 \(r\)，给出无穷多 \(t+rS\) 全素配置，不能将其固定成 \(r=1\) 或保持原先的步长阈值。[Tao 原论文](https://arxiv.org/abs/math/0501314)
