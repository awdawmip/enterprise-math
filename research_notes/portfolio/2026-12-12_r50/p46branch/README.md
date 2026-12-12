# P46 的 Gauss 分歧曲面和两个算术符号

**特征零与特征七下，八对 Gauss 点的分歧推前是单重、绝对不可约的 44 次曲面。** 另两张分别为 54 次与 4 次的曲面也使八次式有重根，原因是不同标签的坐标重合。它们在判别式中分别出现两次和四次，均不出现在八对的分歧推前中。

母题 `EM-FREE-F6D046-RAMANUJAN-GEOMETRY` 的知情 Driver 作者研究，2026-12-12，`EM-DVR-3EFD0A`，PORTABLE。承接[三个主极化商及原始记录](../ramanujan/README.md)，尤其是前稿提出的[次数 44 分解和八对符号](../ramanujan/branch.md)。沿用原作者的极化、Gauss 标签和交数结论。以下为模型内的代数几何推论与精确算法，未独立审查，未准入。未改动领取或控制面，未作原生物理判断。

## 结果

在 $E:y^2=x^3-6x^2+36$、$w^2=y(x^2-12)$ 上，任取商核对应的 $\delta=(r,0)\ne O$。对吹起四个 theta 节点后的十六次 Gauss 映射 $\gamma$，负恒等取商后的八次映射记为 $h$。记 $T_i^\vee$ 为四个节点的对偶切锥，$P$ 为其方程按[原归一](../ramanujan/branch.md)的积。以 $\mathcal B(\mathbf 1)=1$ 归一分歧方程，$q$ 为 $s$ 中 $y$ 的系数。则

$$
 \boxed{h_*R_h=[\mathcal B=0],\qquad
 \gamma_*R_\gamma=\sum_{i=1}^4T_i^\vee+2[\mathcal B=0].}
$$

对 $K=k(\mathbf P^3)$，$k=\mathbf Q(r)$ 或 $\mathbf F_{343}$，八对的置换符号与十六点的置换符号依次给出

$$
 K\!\left(\sqrt{(4r+15)\mathcal B(s)/q^{44}}\right),\qquad
 K\!\left(\sqrt{3P(s)/q^8}\right).
$$

两者的乘积特征给第三个二次域。三个 $r$ 均适用。以上没有把特征七的不可约性外推到其他正特征。

## 方程和依据

| 步骤 | 可复核的内容 |
|---|---|
| [构造八次式](form.md) | 乘积像的十次方程 $\chi$ 由一个 35 阶行列式给出。取 $F=\chi(s^2-\lambda g)$，其常数项和首项系数分别含两组对偶二次式。写出四次式 $W$，证明 $W^4$ 整除判别式 |
| [判别式分解](factor.md) | 两条精确直线与分歧次数界确定 $\operatorname{div}(\mathcal D)=\mathcal B_{44}+2\mathcal E_{54}+4[W=0]$。三者绝对不可约。给出余维一惯性及根差的赋值 |
| [符号常数](sign.md) | 利用直线族上十个因子次序的范数证明总次序符号平凡。常截面的整数矩阵迹确定两个算术常数，包括特征零的常数 |

具体求 $\mathcal B$ 不必展开整张 168 次式再猜哪些因子属于分歧。依[式 (2)](form.md)先求固定 $\chi(\mathbf 1)=1$ 的多项式平方根，再取 $\mathcal D=\operatorname{Disc}_\lambda F$。取四个坐标的所有偏导，令

$$
 J=\gcd(\mathcal D,\partial_0\mathcal D,\ldots,\partial_3\mathcal D),\qquad
 \mathcal B(s)=
 \frac{(\mathcal D W^2/J^2)(s)}{(\mathcal D W^2/J^2)(\mathbf 1)} .
$$

这是精确的多项式方程。由重数 $1,2,4$ 均不被特征整除，$J$ 正比于 $\mathcal E_{54} W^3$，故上式中的多项式除法整除。此公式描述整张曲面，见证直线仅用于证明分解和不可约性。

## 复算

仅需 Python 3.10 以上标准库。在本目录运行

```sh
python3 -BI verify.py | cmp - verification.json
python3 -BI constant.py | cmp - constant.json
```

[有限域代码](verify.py)从乘法表重建两条直线的行列式、判别式及不可约次数。[确定性输出](verification.json)保留两条线上八次式的全部系数、多重因子的首一系数、判别式首项和符号核验。数组均按升幂排列，`F[i][j]` 为 $\lambda^it^j$ 的系数，`simple`、`double`、`quadruple` 各因子只列一次。编码 $x+7y+49z$ 表示 $x+yr+zr^2$，$0\le x,y,z<7$。[整数代码](constant.py)独立从 $\mathbf Z[r]/(r^3-6r^2+36)$ 进行行列式和迹运算，[输出](constant.json)的整数三元组对应 $1,r,r^2$，约化后与有限域程序在常截面处逐项相符。

尚未分类各曲面的奇异轨迹或两两交集上的局部惯性，也未证明其余好特征有相同分解。此处的分歧结论只涉及推前除子，不排除更高余维的特殊纤维。
