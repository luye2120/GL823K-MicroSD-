# 可运行测试｜3 个测试模块，12 个断言用例

这些是**离线、只用 Python 标准库**的可复测脚本（Python 3.12.4 实测），不需要安装嘉立创EDA、不需要账号、不访问网络。它们检查我们真正导出的 `.eprj3`、JLCEDA网表、BOM、Gerber、STEP与成片QA记录，不是把三个概念写成“可运行”。

## 运行

在仓库根目录（本目录的上一级）执行：

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

本次真实运行结果见 `test_results/unittest_run.txt`：**Ran 12 tests … OK**。预计耗时远低于1秒，无额外依赖。

## 三个测试案例

| 模块 | 对应案例/目标 | 验证什么（预期通过） |
|---|---|---|
| `test_01_project_and_artifacts.py` | **案例1：从空白新建的独立可编辑工程** | ①`artifact_manifest.json`中15项设计/导出/QA证据的字节数与SHA-256全部匹配；②新工程manifest名称/描述/格式为folder，created_at=`2026-12-26 22:00:05`，Board/Schematic/Page/PCB命名与实际制作一致；③实际编译的`.esch2`与`.epcb2`各1份且非空、头记录合法。共3个用例。 |
| `test_02_netlist_and_bom.py` | **案例2：连接正确性与BOM一致性** | ①JLCEDA网表12个位号/50个引脚位，projectId与工程验证记录一致；②逐位号逐脚对照冻结金标`expected_netlist.json`（50/50，含J1.9唯一有意NC）；③15个网络成员精确集合，PMOS=`C5.1,J1.4,U1.8`、DP/DM、3.3V/5V成员校验；④BOM 8种料数量合计12、位号无重复、制造商料号与网表逐位号一致。共4个用例。 |
| `test_03_manufacturing_and_delivery_qc.py` | **案例3：导出可读性与交付QC** | ①Gerber ZIP CRC无误、14项、含顶底层/丝印/阻焊/钢网/板框/钻孔等；②STEP>10MB、EasyEDA Pro生成头、≥30个B-rep实体、完整结束；③BOM XLSX是可读OOXML、坐标12条且实际层T；④两版成片记录的哈希/同源视频流/1080×1920/24fps/2640帧/110s/AAC48k/全程解码exit0/0错误/无黑段/无≥0.35s低静音、true peak≤−1；⑤SRT25条编号/单调/范围/首尾及SHA。共5个用例。 |

## 这些测试不能证明什么

- 这是**对实际导出结果和成片QC记录的离线回归/验收**，不是重新跑嘉立创EDA自动布线，不是硬件LVS/信号/性能测试，也没有打样上电。 
- MP4约71MB×2未塞进git历史；仓库`evidence/最终成片QA.json`保留成片哈希、ffprobe与EBU/解码QC，演示视频放公开平台/Release后可用这些哈希校验。 
- 期望网表`expected_netlist.json`是从本次已绘制板图导出后冻结的**as-built金标**，用于防误改回归；它不替代原厂手册/硬件工程师签核。空网络仅J1.9（卡检测，有意悬空/No-Connect），其余所有引脚有网。 
- 测试的通过数不是官方得分，不代表获奖/官方受理。

## 版本

- Python实测：D:\python\python.exe 3.12.4；Windows。所有路径用`pathlib`相对`tests/`上级解析，可在Linux/macOS/CI运行；请保证仓库文件编码/换行不被工具破坏（`.gitattributes`固定文本与关键二进制）。
