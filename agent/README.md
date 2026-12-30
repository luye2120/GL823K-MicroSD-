# Agent 实际动作源码与原始返回（2026-12-26 重画运行）

**这是本次作品真正执行过的动作代码，不是事后编写的示例。** 全部 **43 个 JavaScript 动作脚本** 在 `scripts/`，逐次对应的 **43 份真实 CLI 返回** 在 `raw_returns/`。机器可校验清单：`provenance.json`（顺序、原文件本地mtime、原SHA-256、公开副本SHA-256、红删标记、该次返回是否`ok`）。

> 审核指出“README说明核心AI脚本未公开”。此前我们为避开本机路径而未公开这些文件，这是本次提交材料组织的缺陷；现已把它们实质公开并改正README。没有把原脚本替换成空壳、伪代码或事后重写的通用框架。

## 1. 所报的“Agent”到底是什么

- **模型厂商/执行体**：DeepSeek（深度求索）；模型运行于 DeepSeek Harness 会话，使用终端的官方 `lceda-pro.exe invoke --session … --code-file <脚本> --timeout …` 调用嘉立创EDA专业版 V4.1.128 的 `eda.*` API。模型根据每次真实返回决定下一步；这就是本项目所称的 AI Agent。
- **本项目没有另行发明/打包一个通用自主Agent框架或SDK**，所以没有“agent.py一键跑完”的源码可公开；实际AI产出并落盘、执行的Agent动作源码就是这43个JS脚本。它们包含模型逐步探测库、放置器件、写网络、发现DRC规则、修线、读自动布线失败、补板框、再重试、复盘和导出的全部动作。 
- 模型的权重/推理链不在本仓库（DeepSeek是服务提供方，未开源本会话模型权重）；这里提供可审计的动作源代码、输入/输出、真实工程和可复跑离线断言。**不冒充开源DeepSeek模型或Harness。** 
- 嘉立创EDA API、`lceda-pro.exe`及其运行时是第三方软件，不在本仓库分发；本仓库只公开自己的调用脚本/数据/证据。配音的Edge TTS不是Agent主模型。

## 2. 43个动作的阅读顺序

按`provenance.json`里的`order`，也是原文件写入的先后（UTC+8）：

| 阶段 | 实际脚本（`agent/scripts/`） | 返回/能复核的关键事实 |
|---|---|---|
| 建新工程、选型 | `create_project.js`→`open_new_project.js`→`open_blank_p1.js`→`search_devices.js`/`search_devices2.js`→`device_geometries.js`→`rename_project_docs.js` | `create_project_result.txt`含`projectId=c2ba…`与`t0=2026-12-26T14:00:05.890Z`；`open_new_project_raw.txt`中空白Board1/Schematic1/P1/PCB1；库搜索实际返回；改名后Board/Sch/Page/PCB。`list_projects.js`是开工时库目录探测（原始结果无项目/空），不用于证明历史。 |
| 放符号 | `add_u1.js`→`wait_wire_test.js`→`add_j1_j2.js`→`add_passives.js` | `sch_SourcePrimitiveComponent.add`真实返回primitiveId；`getGeometry`返回实际引脚；引脚net试验见`wire_test_raw.txt`。 |
| 原理图按脚接网/修复标注 | `wire_u1.js`→`wire_j1.js`→`wire_j2.js`→`fix_usb_shield_wires.js`→`wire_passives.js`→`zoom_save_schematic.js` | `sch_SourcePrimitiveWire.add`参数/返回；`wire_passives_raw.txt`回读12器件15网；`fix_usb_shield_wires.js`移除并重画USBA屏蔽地竖排标注；`zoom_save_schematic_raw.txt`含真实截图base64/保存true。 |
| 导入PCB | `open_blank_pcb.js`→`import_changes.js` | `import_changes_raw.txt`真实导入含12器件封装与37飞线；不是手工填的结果JSON。 |
| **真实异常1**：DRC32→30→0 | `sch_drc_probe.js`→`snap_netlabels_to_grid.js`→`reload_sch_drc.js`→`rebuild_wires_on_grid.js` | `sch_drc_probe_raw.txt`/`sch_drc_probe_raw_value.json`（仓库`evidence/`）为32条NETOBJECTONGRID；`snap_netlabels_to_grid_raw.txt`仍30；`rebuild_wires_on_grid.js`重建30条走线使中点网格合规；`rebuild_wires_on_grid_raw.txt`为0；最终`show_final_sch_drc_raw.txt`为`drcN=0`。 |
| 自动布局、**真实异常2**、补板框并重试 | `pcb_start_autolayout.js`→`pcb_poll_autolayout.js`→`pcb_layout_status_zoom.js`→`pcb_start_autoroute.js`→`pcb_inspect_bounds.js`/`inspect_pcb_methods.js`/`pcb_pad_shapes.js`→`pcb_create_outline.js`→`pcb_zoom_outline.js`→`pcb_start_autoroute_retry.js`→`pcb_poll_autoroute.js` | `pcb_start_autolayout_raw.txt`返回autoroute-1；`pcb_start_autoroute_raw.txt`实际`err=自动布线作业启动失败…`、durationMs8；`pcb_create_outline_raw.txt`layer11闭合矩形；`pcb_start_autoroute_retry_raw.txt`得到`autoroute-3`；`pcb_poll_autoroute_raw.txt`含polls/status completed100/log/tracks143/vias9/ratlines total0等。 |
| 铺GND、复验、原生3D、导出 | `pcb_add_ground_pour.js`→`pcb_drc_after_route.js`→`pcb_drc_after_pour.js`→`pcb_capture_3d.js`→`export_manufacturing.js`→`show_final_sch_drc.js`→`final_pcb_drc_ui.js`→`final_verify_design.js` | `pcb_add_ground_pour_raw.txt`建pour/rebuild；`pcb_drc_after_pour_raw.txt`passed0八组；`pcb_capture_3d_raw.txt`返回原生webgpu info及PNG blob/base64；`export_manufacturing_raw.txt`每个文件saved=true及STEP头；最终逐脚验证返回在`final_verify_design_raw.txt`。 |

> 注：`pcb_drc_after_route.js`文件写入时间22:12:15，表中按逻辑阶段就近列；严格先后以`provenance.json`的`order`/时间字段为准。`wire_test_raw.txt`配`wait_wire_test.js`，`create_project_result.txt`配`create_project.js`，其余同名配对。原始JSON返回保留`t0/t1`（UTC）可换算本地+8。 

## 3. 如何实际调用

模型在终端调用嘉立创EDA内置CLI，把每个脚本作为`--code-file`的代码文本送进已启动的编辑器会话；返回原样保存。形状类似：

```powershell
& 'C:\Program Files\Git\bin\bash.exe' -lc '"/d/lceda-pro/lceda-pro.exe" invoke --session <会话ID> --code-file "<repo>/agent/scripts/create_project.js" --timeout 120'
```

- 实际会话ID是临时会话标识，不写入公开仓库；`lceda-pro.exe`路径依安装位置。不是本仓库自动启动的服务。
- 原始调用由内部PowerShell捕获，输出外层包装`{ok,durationMs,value,logs}`后保存为`raw_returns/…`；本仓库就是这些真实捕获文件（仅下述脱敏）。
- 选择动作/判断错误原因/决定重试或改脚本来自DeepSeek模型在Harness内的推理，不是固定`if`流程假装Agent；也不附带模型隐藏思维链。 
- **并非开箱即用一键通用Agent**：脚本含本次真实工程UUID/文档UUID和器件坐标；`create_project.js`再跑会新建另一UUID，后续脚本的`pid`等需要换成新返回的UUID。原轨迹没有实现通用参数化/CLI封装；我们公开原状，不把“可读源码+可跑离线证据”夸成“任意电脑clone一条命令重造整板”。 

## 4. 公开副本的最小脱敏（不改核心逻辑）

原记录在本地`01_records`，42个JS逐字节相同；仅1个有变化：`export_manufacturing.js`里本机D盘输出目录 → `<WORKSPACE>`。原始返回：41个逐字节相同；2个有变化：`create_project_result.txt`里的`teamUuid`→`<REDACTED_TEAM_UUID>`，`list_projects_raw.txt`里的本机工程目录→`<EDA_PROJECTS_DIR>`。`provenance.json`同时记录原文件与公开文件SHA-256及`sanitized/raw_sanitized`。公开副本未删除任何调用、参数、错误或返回数据。 
- 原始raw返回中还含少量API返回的UI截图base64（如`pcb_capture_3d_raw.txt`）；是本项目自己真实生成的新板，不是私人/未授权素材。 
- 文件修改时间取原本地文件系统，只作来源线索；GitHub时间戳从2026-12-28才存在，不能把本地mtime冒充Git提交时间。 
- 与已公开的冻结汇总`evidence/工程验证结果.json`、最终工程/制造文件对照：关键数值（32→0、被拒→autoroute-3、143段/9孔/飞线0/DRCpassed0）一致。`tests/test_04_agent_source_provenance.py`还会核对这43对文件的哈希和关键源码/返回文本。 
