# Riesel 九预算：自适应单坐标读取的精确 R₄ 界与 R₃ 限制下界

2026-12-20，有限余数覆盖的首轮对照。论文层面的算术张量几何尚未用到。

## 模型与既有结论

判定原有覆盖谓词 delta_P(a)≤9。输入是同一根的各指定素数余数；每次读取一个素数坐标的完整余数，下一坐标允许依前次结果决定。计最坏情形下的不同坐标数；不允许以一次操作读取任意合数模数的全部信息。只论总正确的确定性判定。

[R₄ 已有精确相位商](https://github.com/awdawmip/enterprise-math/blob/6eecb7159d46b5ae0b1901af5eb468747091dfd4/research_notes/driver/2026-11-26_riesel_r4_budget9_exact_sensitivity.md)是三个不交组的析取：每组 (n,k) 分别为 (5,5)、(3,2)、(5,3)，该组的 k 种指定颜色各至少出现一次才成功。每色选一固定代表余数，另取余数零作为空色；CRT 保证这些选项可独立实现。

## 精确停止规则和下界

一组读了 q 个坐标、看见 r 种颜色：r=k 则已成功；k−r>n−q 则无法补全。若没有组已成功且尚有可补全组，可令未读全为空色让总体失败，也可按缺色数填满某一可补全组使总体成功。两种补全都对应实际 R₄ 根。

下界对手：每组前 k−1 次查询给 k−1 种互异的固定颜色，以后重复第一种。任何未读完的组总能补全（前 k−1 次之前尚有足够未读位，以后只差一个颜色）；读完的组都失败。故任何提前停止点均有相反结果的两个 CRT 补全，最坏必须读取 5+3+5=13 个坐标。读全为上界，R₄ 的最坏确定性自适应读取次数恰是 13。该规则不依赖组间询问顺序，也不依赖只看抽象颜色：返回每色固定代表即可给完整余数。

[R₃ 的既有 59 坐标分类](https://github.com/awdawmip/enterprise-math/blob/745a30dae754df0e2d57d044e067680f33c70251/research_notes/portable_direct/riesel_nine_complete_20261124/observer/proof.md)已经给出非自适应必要支持；不重新声称发现在 R₃ 的完备性或最大阶 840 上有突破。将 R₃ 限制到 R₄，并令其余支持坐标固定为兼容值，任何 R₃ 确定性自适应判定器仍面对上述 13 次下界，故本轮夹出 [13,59]；**未证明全 R₃ 的精确自适应复杂度**。

## 独立最小极大复算

把状态写为三对 (q,r)。每次选一个尚可补全的组，答案只分为新增一色或没有新增色，两者均可实现；另一种答案不可能减少已见色数。终点按正文判定。执行下列代码得 worst=13, states=1212, terminal=[30,492]（负、正）。这是相位商的精确计算，不是大整数覆盖全分类的复跑。

```js
const gs=[[5,5],[3,2],[5,3]],memo=new Map(),terminal=[0,0];
function d(s){
 const key=s.flat().join(','); if(memo.has(key))return memo.get(key);
 let v;
 if(s.some(([q,r],i)=>r===gs[i][1])){v=0;terminal[1]++;}
 else if(s.every(([q,r],i)=>gs[i][1]-r>gs[i][0]-q)){v=0;terminal[0]++;}
 else{
  v=Infinity;
  for(let i=0;i<s.length;i++){
   const [q,r]=s[i], [n,k]=gs[i]; if(q===n||k-r>n-q)continue;
   const next=b=>s.map((a,j)=>i===j?[q+1,r+b]:a);
   v=Math.min(v,1+Math.max(d(next(0)),d(next(1))));
  }
 }
 memo.set(key,v);return v;
}
const worst=d([[0,0],[0,0],[0,0]]);
console.log({worst,states:memo.size,terminal});
```

## R₃ 加强：34 个坐标的困难子族

利用固定版本的[完整分支编码](https://github.com/awdawmip/enterprise-math/blob/c303252ce27efacc3b08d8318140d6ba367c7177/research_notes/portable_direct/riesel_r3_exact_nine_density_20261125/replay.py)、[零 W 分支](https://github.com/awdawmip/enterprise-math/blob/c303252ce27efacc3b08d8318140d6ba367c7177/research_notes/portable_direct/riesel_r3_exact_nine_density_20261125/zero_input.py)及[分组](https://github.com/awdawmip/enterprise-math/blob/c303252ce27efacc3b08d8318140d6ba367c7177/research_notes/portable_direct/riesel_r3_exact_nine_density_20261125/both_groups.json)。每组中每个素数可以独立选下表的一种相位或失活，另外 25 个支持坐标一律失活。令 n=8+12v，w 相位 c 对应 v=2+3c，t 相位 c 对应 v=2+12c。用同一个符号代表实现非零相位，失活取余数零。对该表 34 个素数做精确 BigInt 核对，允许的非零相位在每个素数的有效周期内互异；CRT 因而实现所有组合。

| 组 | 坐标数 | 允许的非零相位 |
|---|---:|---|
| Z7 | 4 | w=0 |
| G7 | 5 | w=1,2,3,5 |
| B8 | 6 | t=0 |
| F16 | 5 | t=1,3 |
| D6、R12 | 2+3 | t=0,2 |
| C10、H20 | 4+5 | t=0,2,4 |

47 个零 W 型都至少要求三个不同 Z7 行，消失；含 Z7 行的八预算型及恰一 W 型均要求四个不同的行，也消失。剩下的八预算 B8 型要求 w=0,4（t=0,1），后色被禁；D6 型 w=0,2 在 w 周期 6 下推出 t=0,2（w=0,8），C10 型 w=0,6,8 在 w 周期 10 下推出 t=0,4,2（w=0,16,8）。后两者已被相应双 W 型包含。在六个双 W 型中，B8 双色和 B8=t1 的二进分支消失。用“全部指定色出现”作为组成功，余下谓词恰为四个不交读数块的析取：

1. Z7 出现指定色，且 G7 四色齐；
2. B8 出现指定色，且 F16 两色齐；
3. D6+R12 两色齐；
4. C10+H20 三色齐。

颜色组的对手可将最后一个答案保留为可选的成功或失败：此前先给 k−1 个不同色，再重复第一色；k=1 时此前全给空色。两个不交组作 AND 时，让先完成者返回成功，后完成者的末答仍可决定 AND。各块作 OR 时，使先完成的块全失败，最后一块仍可两选。因此即使交错读取，也要读 9+11+5+9=34 次。读取全部这 34 个变量足以判定子族，子族精确为 34；全 R₃ 因而满足 34≤D≤59。

复核：查对上述两个分支生成器并以整数求有效周期；委派复核另以 5,040 个 v 位置上的直接周期掩码在 274 个配置上对照（204 真、70 假，零差异），包括全失活、单块覆盖及逐项删通道。抽样不是完备性来源；完备性来自对四类分支的上述代入。本条仍不声称运用了 ATG 定理，也不声称解决了全 R₃ 自适应精确值。

接续：继续寻找更硬的子族，或实际给出低于 59 的全族确定性决策上界。只增加坐标敏感性个数不足以给自适应下界。
