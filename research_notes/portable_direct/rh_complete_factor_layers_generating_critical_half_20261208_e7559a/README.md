# Round22: 完整素因子层与临界截断剩余

主报告为 `REPORT.md`。数学证明及证书位于根目录和
`arithmetic/`、`generating/`、`critical/`、`shifted/`。

## 复算本轮新证据

需要 Python3 标准库，不需要外部数值库、网络、原 G 查询或零点输入。
完整交付包保留了全部前驱，解压后执行：

```bash
python -B replay.py
```

若工作目录只含新材料，提供已经验证的完整第21轮目录：

```bash
python -B replay.py --previous /absolute/path/to/complete/round21
```

入口核对六份冻结输入，执行五个新生成器，比对六份保存 JSON 的完整字节。
截断调节分支读取同次新生成的三素因子常数证书，保留跨分支依赖。
脚本不执行任何前驱主程序；所有临时重放输出自动清理，留下
`REPLAY_RESULT.json`。

有限复算不能替代完整固定层、整生成函数及下一阶渐近式的数学证明。
主张范围、固定/移动参数量词、源误差与未关闭对象均在相应论文中明确。
作者核对见 `AUTHOR_CHECKS.md` 和各分支的具体记录。

## 保存范围

Source 中只保存本轮新增科学材料。完整 ZIP 同时保留714文件的完整第21轮
包，作为确定性恢复与依赖追踪用途。前驱位于
`previous/riemann_semiprime_entropy_fixed_factor_residual_spectrum_20261205/`。
递归前驱内容不被当作本轮新执行或新审查。

`SOURCE_MANIFEST.json` 记录新增科学材料的路径、长度、SHA256 和 Git blob。
发布后的真实 Source/Activity/全局日志回执在 `publication/`。
`PACKAGE_MANIFEST.json` 覆盖交付包中除其自身外的全部文件；外部交付回执
记录整个 ZIP 与报告的最终 SHA256、实际保存 IDs 及备份完整下载核对。

历史 formal Result 失败状态保持记录范围。本包只交付作者证明、有限证据及
可继续研究的准确前沿，不修改共同 Task、owner、claim 或 formal Review。
