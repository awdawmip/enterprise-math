# 第15轮研究包

先读 REPORT.md。保持原固定核 \(G=G_2\)、完整整数背景、普通素数和真实端点。

本轮新增：原核真实 Gram 对角渐近、最优有理除数投影与已支付的对角主项减半；明确临界高度与零自由区转移；深负正平滑观察到原整数负见证的有效返回；未取得谱边缘的深度计数和严格方法边界。

完整交付包中，直接执行：

~~~bash
python3 replay.py
~~~

若只从科学源码下载本轮目录，先取得第14轮完整包，再指定：

~~~bash
python3 replay.py --previous /absolute/path/to/riemann_density_tail_arbitrary_power_sampling_20261201
~~~

仅使用 Python 标准库。11份冻结依赖须全部哈希匹配，六份新证书须全部 BYTE_EXACT。程序不重跑旧主程序；原核 Gram 分支重新筛至32768并取得3512条有限素数对数，导入旧区间工具的初始化费用已计入。

前驱完整436份文件位于 previous/riemann_density_tail_arbitrary_power_sampling_20261201。原包中的更早依赖、历史报告、脚本和证书全部保留。该目录的旧 replay.py 属于旧批次，不由本轮统一入口执行。

数学推导、有限认证、作者交叉核对、科学 Source、Activity、formal Result 与独立 Review 的范围分别记录。当前原核数值正性上端仍为第14轮的 \(10^{29}\)；实际无界负例数量节省和相关正部上界仍开放。
