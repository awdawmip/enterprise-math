# Beal 手稿的算术张量几何有限化：两段精确复算

2026-12-20。只复算原论文给定局部估计之后的高界算术，以及原论文的一个独立有限子情形；这不是重证 Beal 全定理或完整 ATG 底层引理。

## 原文两分支收尾：从局部估计到 2^57

[Beal 原稿定理 1.2](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L125-L154)设 \(T_1+T_2+T_3=0\) 为两两互素、各 3-full 的非零整数，且选定两项在除 3 外的每个素因子处重数至少 4。令 \(H=\log M\)，\(M=\max|T_i|\)。[原文的两分支收尾](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2721-L2740)按比例是否超过 1/2 应用两种局部比较。把原文 \(g_1=.05112,F=.17311,G_3=.10009\) 当精确有理数，两个上界分别为
\[
 \frac{.2182+.05112\log2}{1933/300000},\quad
 \frac{.592+.10009\log2}{5027/300000}.
\]
分母均正。要证明它们小于 \(57\log2\)，等价于 \((6323/20000)\log2>.2182\) 和 \((2672/3125)\log2>.592\)。以 \(\log2>2(1/3+1/81+1/1215)=842/1215\) 代入，左右差各至少 \(10853/12150000\) 和 \(2074/3796875\)，均为严格正。由此 \(M<2^{57}\)。这一遍重算不取代上游的局部与无穷地方估计，；全量扫描另见末节。

## 新的独立复算：三个指数都至少为 4

此时三项均为 4-full，所以原文三项乘积 \(P(T_1T_2T_3)=1\)，由定理 1.2 第二条可直接取 \(M<2^{42}\)。以下代码完整扫描这一个子情形。枚举正数值而非指数三元组，1 单列；基数≥2 时指数最多 41。若 gcd(x,y)=1 且 x+y=z，则三数两两互素，反之亦然。若基数没有共同素因子，等式必给出这种本原和。

执行结果：2,010 个不同正幂值、1,893,953 个低于界的无序加数对、58 个和仍在正幂集合中，**本原命中 0**。包含未通过的非本原测试例 \(16+16=32\)，说明测试不是把所有和直接判为失败。

```js
const L=2n**42n,A=new Set([1n]);
for(let e=4;2n**BigInt(e)<L;e++){
 for(let a=2n;;a++){const v=a**BigInt(e);if(v>=L)break;A.add(v);}
}
const V=[...A].sort((a,b)=>a<b?-1:a>b?1:0);
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
let pairs=0,hits=0,primitive=0;
for(let i=0;i<V.length;i++)for(let j=i;j<V.length;j++){
 const z=V[i]+V[j]; if(z>=L)break; pairs++;
 if(A.has(z)){hits++; if(gcd(V[i],V[j])===1n)primitive++;}
}
console.log(V.length,pairs,hits,primitive);
// 2010 1893953 58 0
```

所覆盖的是全 ≥4 子情形；含三次幂的分支没有在此被重新证明。[MIT 的核验](https://math.mit.edu/~drew/beal/)明确说明原稿和 Lean 的证明路径不同。本记只复算了原稿链条上的明确环节，不以 Lean 的外部核验代替对那些环节的数学审核。

## 云端原生全量复验：至多一个三次幂

另用 [C++17 脚本](./beal_bounded_replay.cpp) 独立生成 S（至少四次幂）和 T（S 加立方），并对所有 u≤v∈S 检查 u+v 和 v−u 是否属于 T。S 的任两成员同第三个值组成一式，当且仅当满足相应和／差；用 gcd(u,v)=1 判本原。两个模过滤只是必要预检，每个命中仍做精确 64 位集合查找。保存源码即实际编译的版本。

实测退出码 0，用时 20.031 秒；S=23,299，T=546,773，候选对 271,433,350，和命中 167 个、差命中 258 个，**两边本原命中均为零**。数量与[原文 §2.1](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L311-L370)逐项一致。与 §7.3 的 2^57 高度界合并后，复算覆盖了至多一个三次幂的整个有限分支；至少两个三次幂、上游的局部高度引理和 Lean 的检查不属于本次全量复验。
