# 第 13 轮：固定正平滑与多对数有限观察

主报告：`REPORT.md`。融合证明：`FINITE_POSITIVE_SMOOTHING_RETURN.md`。

本轮新结果是新固定正平滑核的低观察数、正尾有限化及误差完整支付；不是已证明 RH、原真实帽亏缺或真实骨架锚点控制。全部核验是作者证明与作者复算，非独立 Review。

## 一次统一复算

在解压后的本轮归档根运行：

```bash
python replay.py
```

若使用当前研究工作目录，则显式指定前驱：

```bash
python research_round13/replay.py \
  --previous deliverables/riemann_finite_height_sign_exception_counts_20261130
```

程序先核对五个固定前驱文件，然后只执行四个本轮生成器，在临时目录输出并与保存证书逐字比较。旧归档主程序不会执行；有限源分支导入旧 helper 的初始化成本计入。默认输出 `REPLAY_RESULT.json`，可用 `--output` 指定另一位置。

## 完整归档

`previous/riemann_finite_height_sign_exception_counts_20261130` 保存上一轮 ZIP 的全部 378 个文件，字节不变；其内部又保留此前依赖链。`MANIFEST.json` 记录本轮 Source 文件身份，`PACKAGE_MANIFEST.json` 记录完整交付包身份，`PUBLICATION_RECEIPTS.json` 保存已验证项目写入的引用。

不要把本轮有限参数核验、28 个小规模真实源值、无限窗解析定理、尚未取得的实际大窗 Gauss 列表混为同一证据。范围见 `VALIDATION.md`。
