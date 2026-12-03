# 第17轮：合数源块、可求和误差、幂次检查窗与两盒实现

日期：2026-12-03。沿用 EM-DIRECT-E7559A / TASK_RESEARCH。
先读 REPORT.md；它自包含说明本轮结论、关键推导、数值结果及尚未关闭的对象。

| 对象 | 证明／实现入口 |
|---|---|
| 整块合数源能量和剩余真实相关 | arithmetic/SMALL_PRIME_COMPOSITE_BLOCKS_AND_ROUGH_CORRELATIONS.md |
| 全部归一化矩和可求和背景尾 | SUMMABLE_ERRORS_AND_LINEAR_NEGATIVE_BUDGETS.md |
| 每个幂次窗深计数与误差门槛 | spectral/POWER_WINDOWS_DEEP_COUNTS_AND_ERROR_THRESHOLD.md |
| 目标 Schur 谱常数 | spectral/TARGETED_GRAM_CERTIFICATE.md |
| 两连续盒、正帽卷积、实际原 G 积分 | sampling/TWO_BOX_HAT_IMPLEMENTATION.md |
| 新分支合并及候选源占比推论 | REPORT.md 第2.4及3.4节 |

## 统一复算

只需要 Python 3 标准库。在解压后的包根目录执行：

~~~bash
python3 replay.py
~~~

只取得本轮科学源码时，给出完整第16轮包：

~~~bash
python3 replay.py --previous /absolute/path/to/riemann_lattice_fifth_diagonal_gaussian_limits_20261203
~~~

入口核对12份冻结依赖，在临时目录重生4份主要新证书，逐字比较，
并核对18个家族窗口的旧有理质量、6个完整合数 Gram 恒等式和新旧代码绑定。
前驱主程序不运行。初次统一重放已实际完成并保存 PASS 于 REPLAY_RESULT.json。
再次运行会写入相同结构的本轮重放结果。

主要新证书为：

- summable_background_certificate.json；
- arithmetic/composite_blocks_certificate.json；
- spectral/power_window_certificate.json；
- sampling/two_box_hat_certificate.json。

作者另有一个小型辅助输出 spectral/two_box_author_algebra_check.json，
它只检查独立帽概率、朴素卷积、常数／恒等函数查询和保存证书一致性，
没有重新生成实际高层原 G。它不计入上述四份主要证书。
完整工作布局下可运行 spectral/crosscheck_two_box_algebra.py --root WORK_ROOT，
其中 WORK_ROOT 下有 research_round16、research_round17 两个目录。
在解压包内也可用临时路径路由：

~~~python
from pathlib import Path
import subprocess, sys, tempfile
here = Path.cwd().resolve()
previous = here / "previous/riemann_lattice_fifth_diagonal_gaussian_limits_20261203"
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / "research_round16").symlink_to(previous, target_is_directory=True)
    (root / "research_round17").symlink_to(here, target_is_directory=True)
    subprocess.run([
        sys.executable, str(here / "spectral/crosscheck_two_box_algebra.py"),
        "--root", str(root), "--output", str(root / "author_check.json")
    ], check=True)
    assert (root / "author_check.json").read_bytes() == (
        here / "spectral/two_box_author_algebra_check.json").read_bytes()
~~~

## 证据与成本

VALIDATION.md 汇总实际执行和数值范围，AUTHOR_CROSSCHECKS.md 汇总不同作者的核查。
SOURCE_MANIFEST.json 固定科学文件；
完整交付包的 PUBLICATION_RECEIPTS.json 与 PACKAGE_MANIFEST.json
记录远端 Source／Activity／journal 及内容哈希。
previous/ 完整保留第16轮511份文件和嵌套前驱。

新观察保留原 G2 的全部整数／合数背景、普通素数、原权及真实端点。
已支付的合数块上界不等于剩余互素源上界。
背景误差总量有限不等于实际负预算有限。
648个内部正帽位置不等于648个完整输入，也不是等比例运行时间声明。
作者核查、合成负函数和有理 Gram 例子都按真实身份标注。

本轮没有正式独立 Review 或新 formal Result；
历史 NATIVE_GLOBAL_AUDIT_INPUT_BUDGET_EXCEEDED 保持不变。
