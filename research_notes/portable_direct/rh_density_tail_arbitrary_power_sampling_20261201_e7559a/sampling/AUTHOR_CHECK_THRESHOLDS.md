# 作者交叉核查：带负阈值的通用alpha计数

日期：2026-12-01（Asia/Hong_Kong）。核对材料：本轮 `exceptions/BUFFERED_EXCEPTION_COUNTS.md`。

已核对其依赖与本分支原固定核采样定理之间的连接：任意预先固定 \(0<\alpha\le1\)，
节点 \(M_k=2^{\lceil\alpha k\rceil}\)，准确帽权满足
\(\sum\mu_i\le2/X\)、\(\max\mu_i\le2/(M_kX)\le2X^{-1-\alpha}\)，
同符号节点平方预算的上指数恰为 \(\kappa=2\Theta-1\)。因此阈值稿的通用输入成立。

对 \(L_k\ge1\)、\(L_k=X^{o(1)}\)，把节点按
\(G(x_i)<-\sqrt X L_k\) 分开，正确得到
\(A_{k,-}^2\ll L_k^2+X^{\kappa-\alpha}J_k^{\rm deep}\)。
非RH的正指数κ与总节点数上界共同迫使大负例计数的上指数为alpha。

误差阈值核查：

- 若 \(|v_i-G_i|\le\sqrt X E_k\)，则真实
  \(G_i<-\sqrt X(2E_k+L_k)\) 蕴含
  \(v_i<-\sqrt X(E_k+L_k)\)。因子2正确，严格不等号保持。
- 若区间 \([l_i,u_i]\) 含G且宽不超过 \(\sqrt X E_k\)，则
  \(u_i\le G_i+\sqrt X E_k\)。真实
  \(G_i<-\sqrt X(E_k+L_k)\) 已保证
  \(u_i<-\sqrt X L_k\)，此处只需一个E。
- RH下真实值最终严格正，前述两种统计都最终为空；无需把次多项式E误写成趋零。
- 对真实移动匹配，\(|e(x)|\le2x\log2\,\eta_{8X}\) 在 \(x\in[X,2X]\) 上可取
  \(E_k=4\log2\,\eta_{8X}\sqrt X\)。将其保持为次多项式上增长即可应用带负阈值版本。

以上核查未发现证明缺口。零阈值最终正性或“未认证正节点”判据仍保留前驱的
\(o(\sqrt X)\) 精度条件；阈值稿没有将两者混淆。

本记录是同一作者团队的交叉检查，不是独立 Review 或形式验证。
