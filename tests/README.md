# 可运行测试｜4 个测试模块，17 个断言用例

这些是**离线、只用 Python 标准库**的可复测脚本（Python 3.12.4 实测），不需要安装嘉立创EDA、不需要账号、不访问网络。它们检查我们真正导出的 `.eprj3`、JLCEDA网表、BOM、Gerber、STEP、成片QA记录，以及审核整改后公开的43对Agent动作脚本/原始返回。

## 运行

在仓库根目录（本目录的上一级）执行：

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

本次真实运行结果见 `test_results/unittest_run.txt`：**Ran 17 tests in 0.783s — OK**。预计耗时约1秒内，无额外依赖。

## 测试案例

| 模块 | 对应案例/目标 | 验证什么（预期通过） |
|---|---|---|
| `test_01_project_and_artifacts.py` | **案例1：从空白新建的独立可编辑工程** | ①`artifact_manifest.json`中15项设计/导出/QA证据的字节数与SHA-256全部匹配；②新工程manifest名称/描述/格式为folder，created_at=`2026-12-26 22:00:05`，Board/Schematic/Page/PCB命名与实际制作一致；③实际编译的`.esch2`与`.epcb2`各1份且非空、头记录合法。共3个用例。 |
| `test_02_netlist_and_bom.py` | **案例2：连接正确性与BOM一致性** | ①JLCEDA网表12个位号/50个引脚位，projectId与工程验证记录一致；②逐位号逐脚对照冻结金标`expected_netlist.json`（50/50，含J1.9唯一有意NC）；③15个网络成员精确集合，PMOS=`C5.1,J1.4,U1.8`、DP/DM、3.3V/5V成员校验；④BOM 8种料数量合计12、位号无重复、制造商料号与网表逐位号一致。共4个用例。 |
| `test_03_manufacturing_and_delivery_qc.py` | **案例3：导出可读性与交付QC** | ①Gerber ZIP CRC无误、14项、含顶底层/丝印/阻焊/钢网/板框/钻孔等；②STEP>10MB、EasyEDA Pro生成头、≥30个B-rep实体、完整结束；③BOM XLSX是可读OOXML、坐标12条且实际层T；④两版成片记录的哈希/同源视频流/1080×1920/24fps/2640帧/110s/AAC48k/全程解码exit0/0错误/无黑段/无≥0.35s低静音、true peak≤−1；⑤SRT25条编号/单调/范围/首尾及SHA。共5个用例。 |
| `test_04_agent_source_provenance.py` | **案例4（审核整改新增）：真实Agent动作源码与原始返回可核验** | ①43个JS+43份原始返回均公开、逐文件SHA256与`agent/provenance.json`一致、顺序/来源日期正确；②只3处最小脱敏，无原目录/团队UUID泄漏；③关键`eda.*`真实调用不是空壳；④原始返回含32→30→0 DRC、首次自动布线实际异常、补框后autoroute-3、143走线/9Via/飞线0/DRC passed0/6项导出saved；⑤README不得再称源码不公开、不得把本地mtime冒充Git历史。共5个用例。 |

## 这些测试不能证明什么

- 这是**对实际导出结果、原始CLI返回和成片QC记录的离线回归/验收**，不是重新跑嘉立创EDA自动布线，不是硬件LVS/信号/性能测试，也没有打样上电。`test_04`证明公开副本与本地记录/返回一致；本地mtime是未认证的来源线索，不等同Git历史。 
- MP4约71MB×2未塞进git历史；仓库`evidence/最终成片QA.json`保留成片哈希、ffprobe与EBU/解码QC，演示视频放公开平台/Release后可用这些哈希校验。 
- 期望网表`expected_netlist.json`是从本次已绘制板图导出后冻结的**as-built金标**，用于防误改回归；它不替代原厂手册/硬件工程师签核。空网络仅J1.9（卡检测，有意悬空/No-Connect），其余所有引脚有网。 
- 测试的通过数不是官方得分，不代表获奖/官方受理。

## 版本

- Python实测：3.12.4；Windows。所有路径用`pathlib`相对`tests/`上级解析，可在Linux/macOS/CI运行；`.gitattributes`尽量保护记录字节不被换行规则改变；若传输工具改写编码，请重新clone仓库而不是手工复制文本。
