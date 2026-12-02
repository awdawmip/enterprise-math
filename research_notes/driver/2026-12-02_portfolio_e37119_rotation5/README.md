# 第五轮科研交接：Weil 紧窗、三分壳层和内部相位尺度

2026-12-02，北京时间。起始账本 r390 的 75 个可分配母题中，21 个仅获过一次定时服务，54 个获过两次，无在途。从一次组中选择本轮三个不同方向；本次前台协作不计入定时份额。[选题账本](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/research_controls/mother_problem_service_ledger.json)

## 有界窗定理的审查入口

采用 Zhu v2 的规范，若可容许复函数 f 支撑于 [−L,L] 且 0.8≤L≤(log 5)/2，则本轮作者证书给出 **Q(f)≥8×10⁻²⁰‖f‖₂²**。公开论文的已证下界止于 L=0.8。本轮在较大端点生成两块 150×150 的真实有限头，验证带外和全部遗漏模态的误差，再靠物理支撑包含覆盖中间所有窗口。论文原有 L=0.8 奇块基准使用 T=150。本轮端点使用 T=240；T=200 奇部反例针对该截频的下界算子。这个有界结果不推出所有支撑的 Weil 判据。[定理、假设和误差预算](weil.md) · [独立可下载的证书程序](weil_certificate.py) · [公开论文](https://arxiv.org/html/2608.24827v2)

结果归入既有数学刊物 `RS-RH-WEIL-L5-SCHUR-CERT` / `TP2-836A025740E28C349B4D`。后续可直接从本目录运行 `python weil_certificate.py`、`python weil_certificate.py --repeat` 和 `python weil_certificate.py --witness`，使用 python-flint 0.9.0。独立复核应从原显式公式检查傅里叶归一化、奇宇称负极项、端点素数 5 的零重叠、每条目的积分误差如何传到整块以及无限尾的 Schur 余量。当前为前台作者计算及同组复查，结论等待独立签收。原刊物保留正式回传与审核职责；合数道路的无界一致能量估计仍有不同目标。[原任务及验收](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/research_tasks/RH_WEIL_L5_SCHUR_CERT_20260909.md#L145) · [原刊物](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/research_task_records/RS-RH-WEIL-L5-SCHUR-CERT/TP2-836A025740E28C349B4D.json)

## 另外两个低水位问题

| 母题 | 已复核的增量 | 原生模型待补的条件 |
| --- | --- | --- |
| 三分生成性 | 在已对齐的单位壳层步进上读取同一个零值传感器，偏移 3、5、7 的三个二值量即可恢复当前五种余数，两次不足。确定十相位需要四个适当偏移或五次连续读取。[解码表及验证器](trisector.md) | 须给出可用的同步、步进和记忆；此前显式 N2 读出及被隔离审查的范围各沿冻结记录，本轮不新增准入。 |
| W59A 内部相位 | 四内点两端口的相对首返交比消去正的端口乘数。若外部指数停留模型的频率 s>0 已标定，则 J=[c/(2c+s)]² 唯一恢复尺度 c；只观察跳转次序时 J=1/4。27 组参数通过已有的精确有理数端口实现。[推导与复算](phase.md) | P000 的实际三元事件是否产生所需端口与独立时钟，仍待构造。 |

两条线共享同一条观测够不够辨认目标的数学判据。在明确独立的乘积模型中，若靶容量须精确读出、速率允许乘法因子 τ 的误差，最少附加标记数恰为 3 倍的速率区间覆盖数。这里没有把抽象乘积认作同一个物理载体。三分的已入库 N2 读出和 W59A 归一化职责各自保持原归属。[共用引理及六种标记的例子](observation.md) · [已有 N2 结论](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/research_notes/NATIVE_TRISECTOR_BALANCED_ORBIT_BARYCENTER_READOUT_FOUNDATION_CONSEQUENCE_20260827.md) · [绑定隔离依据](https://github.com/awdawmip/enterprise-math/blob/327685fa89ff612c1001813a182ebfc4b7f04451/research_result_review_binding_quarantines.json)

下轮从实时低水位选择不同母题。本次三项研究没有新建重复任务；Weil 证据沿原刊物核验，其他母题可继续轮换。
