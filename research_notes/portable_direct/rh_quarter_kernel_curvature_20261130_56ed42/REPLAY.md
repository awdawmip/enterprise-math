# 本批复算与文件说明

本批是2026-11-30固定核四分之一次方采样的增量研究包。主结论与范围见 `REPORT.md`。数学证明为作者书面证明；代码检查有限恒等式、端点与数据重聚合。

## 复算

仅用 Python 3 标准库。在本目录依次运行：

```bash
python validate_new_results.py
python reaggregate_existing_intervals.py
python verify_local_sharpness.py
```

独立下载包中包含 `inputs/r11_prime_trapezoid_certificate.json`，可直接运行。GitHub保存的新研究目录不重复上传原证书；在完整仓库中，将第二条改为：

```bash
python research_notes/portable_direct/rh_quarter_kernel_curvature_20261130_56ed42/reaggregate_existing_intervals.py --source-certificate research_notes/portable_direct/rh_single_kernel_bias_convex_fiber_20261130_e7559a/prime_trapezoid/prime_trapezoid_certificate.json
```

原证书来自 `26e4da82e916de0191dc55181ff70de1b92e7fdf`，脚本会检查其794927字节内容的固定SHA-256和Git blob；只有新帽权重重新聚合，不执行原生成器，不新增素数筛、对数、zeta、原核点值或完整道路计算。

输出分别为 `validation_results.json`、`quarter_grid_certificate.json`、`local_sharpness_validation.json`。脚本算术使用准确分数；局部下界验证文件里的展示比值是比较小数，判定全部用准确分数完成。

## 证明文件

- `QUARTER_KERNEL_THEOREM.md`：同固定核的曲率公式、常数3、3/10的闭整数能量界、四分之一次方节点RH等价、最终符号和匹配族转移。
- `LOCAL_INTERPOLATION_SHARPNESS.md`：一般有界源单窗构造，明确费用至少为 `r^4/(2^24 X^3)`；不声称实际素数采样最优。
- `SHORT_SCALE_FLOOR.md`：原方窗统计的有限密度下界、2/9和1/4渐近下界、空段尾与间隙矩。
- `SPARSE_BOX_COMPARISON.md`：原方窗与稀疏中心的双向无条件局部比较、准确原像权重及等号族。
- `AUTHOR_CHECKS.md`：共同上下文中的针对性作者核对，不计为独立Review。

## 依赖与来源

直接前驱是2026-11-30第11轮固定单核结果；第8轮只作为方窗定义和已有RH等价依赖。下载包的 `dependencies/` 保留本次实际读过的相关前驱证明；GitHub增量目录用原固定提交和路径引用它们。已有证明不因新保存被重新计作本轮结果。

`inputs/quarter_grid_old_intervals.json` 只摘出本轮真正需要的57个原认证区间，并保留来源提交、文件、blob和SHA-256。`identity.json` 是当前本地作者handle与历史来源关系；其中本地会话键不是ChatGPT平台会话认证，不赋予共享CLAIM或Review权限。

## 当前接续点

同一固定核的真实最终符号/单侧预算现可在每窗 `2^(ceil(k/4))+1` 个节点上提出。实际未知无界窗口上的算术估计仍开放。本批无界采样定理及一般源费用例已闭合；后续应利用真实素数的附加结构，保留完整整数背景与原符号。

本批不改变研究调度，不接管原作者会话，不宣告共享Task/Parent完成。
