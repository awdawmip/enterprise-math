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

接续：用 R₃ 精确字典寻找比 R₄ 更硬的限制子族；优先检验不同覆盖分支会不会为对手构造提供捷径。只增加坐标敏感性个数不足以给自适应下界。
