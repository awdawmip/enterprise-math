# 第20轮完整复算包

日期：2026-12-05，Asia/Hong_Kong。
身份：EM-DIRECT-E7559A / TASK_RESEARCH。

REPORT.md为完整中文研究报告。主要结果是实际保留合数相关的正负子块与
全pc块负主项、正窗及硬窗完整整数转移、原单侧累计能量的收敛差常数，
以及实际轮积的负1/log z次项。实际总保留相关的无界上界仍开放。

## 重放本轮新证据

解压ZIP后，进入含本README的目录，运行：

    python3 -B replay.py

依赖Python3及SymPy1.14.0。精确观察到的运行版本保存在REPLAY_RESULT.json。
两个有理分支只需Python标准库；根与正窗分支使用SymPy准确符号运算。
在已具备这些运行依赖的环境中，复算无需网络。

统一入口读取12份固定前驱文件作SHA256核验，
只运行三个新分支入口和内置的根两源样例，
将输出写入临时目录并与本轮保存的四类证据逐字比较。
原来的四分点、半整数及整数导数原子都按真实相位进入样例。
统一入口还核对三组参数区域的有理指数，不执行任何旧轮次主程序。

本轮实际统一执行一次，结果PASS，四类输出均BYTE_EXACT。
再次执行会产生所列计算成本，并更新REPLAY_RESULT.json。
字节比较使用所记运行依赖；不同符号系统版本可能产生表达形式差异，
这时应对准确差式作定向核查，不能修改固定结果来掩盖数学差异。

若只下载本轮科学源，可指向已经保存的完整第19轮根目录：

    python3 -B replay.py --previous /absolute/path/to/riemann_mixed_windows_dickman_integer_diagonal_20261205

## 包内结构

- REPORT.md：完整报告与本轮结论。
- HARD_WINDOWS_AND_CUMULATIVE_ONE_SIDED_ENERGY.md：根完整证明。
- arithmetic：真实合数子块、全pc块、准确有限样例和作者检查。
- diagonal：Dickman下一阶证明、有限矩结构证书及来源说明。
- sampling：正窗全能量/混合项整数化、真实相位证书及作者检查。
- REPLAY_DEPENDENCIES.json：可执行入口实际使用的冻结输入。
- SOURCE_MANIFEST.json：全部本轮科学源文件的字节绑定。
- publication：已核Source、Activity及全局进展记录。
- previous/riemann_mixed_windows_dickman_integer_diagonal_20261205：
  完整632文件前驱包，递归保留其更早输入。
- PACKAGE_MANIFEST.json：整个交付包（自身除外）的内容哈希与计数。

分支依赖文件中的previous/round19与previous/round18是逻辑标签；
准确磁盘映射在根REPLAY_DEPENDENCIES.json的logical_label_resolution中。
所有实际执行的相对输入均由根--previous路径解析。

## 证据含义

无界结论由四份完整书面证明及明确前驱命题承担。
有限样例验证其声明的实际输入、符号、分数相位与有理常数；
未作为RH或全参数穷尽证明。
AUTHOR_CHECKS.md逐一给出实际作者核查范围和版本。
没有新增正式独立Review，历史正式失败状态保持原样。
