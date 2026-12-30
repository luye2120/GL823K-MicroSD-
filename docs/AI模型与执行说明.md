# AI 模型与执行说明

## 模型厂商与角色

- **AI模型厂商：DeepSeek（深度求索）**。本次实际执行体是 DeepSeek Harness 会话中的 DeepSeek 模型（会话模型标识为 deepseek-flash 系列）；没有使用OpenAI ChatGPT、Codex或Anthropic模型执行本工程。
- **执行环境**：DeepSeek Harness Agent，通过嘉立创EDA专业版 V4.1.128 内置CLI的 `invoke` 在已打开的真实编辑器会话中运行 JavaScript 调用官方 `eda.*` API。不是把截图拼成“AI画的”，不是手工造一份JSON冒充EDA输出。
- **软件厂商（工具环境，不等同模型厂商）**：嘉立创EDA / JLCEDA专业版4.1.128。它提供原理图、PCB、DRC、自动布局/布线、3D与制造导出功能；Agent负责调用、判断、处理异常和整理证据。
- **语音/剪辑工具**：Microsoft Edge TTS `zh-CN-YunxiNeural` 仅合成旁白；HyperFrames0.9.77/GSAP用于成片编排与渲染；FFmpeg用于编码/测量。它们不是主模型，也不改变“AI模型厂商DeepSeek”的事实。

**审核整改后源码位置（2026-12-30）**：`agent/scripts/`43个JS是本次真正发送给嘉立创EDA CLI的逐步动作代码，`agent/raw_returns/`是逐次真实返回，顺序/哈希/最小脱敏见`agent/provenance.json`。项目没有另行构建通用Agent SDK或模型权重；DeepSeek Harness是执行环境，模型据工具返回决定下一步。公开脚本不可冒充一键重跑任意工程的成品，原始文件mtime也不等同GitHub历史。

## 可归结为AI Agent的什么能力

1. **理解目标与约束**：用户要求“自己重新画一遍、记录过程、突出嘉立创EDA标签、做比赛演示”。Agent决定另建独立工程、旧工程只读，用真实操作做过程片。 
2. **工具发现与多步执行**：读取本机CLI文档、查器件库、回读几何、批量放置/接线、回读网表，不只输出方案文字。 
3. **自检与异常处理**：首轮DRC 32条时读原始规则、定位栅格原因，尝试后仍30条不谎报，重建到0；首次自动布线报错后补板框重试。 
4. **验证与诚实表达**：独立逐脚比较、用真实DRC页签/图像证据；片中明确没打样/上电/性能实测，不把DRC0说成能量产。 
5. **交付与复现**：整理可编辑工程、制造文件、真实窗口快照、43个实际动作JS/43份原始返回、可编辑影片、字幕、4个离线测试模块。

## 真实操作方式（不是一键生成）

- 新工程：`dmt_Project.createProject` → `openProject` → `waitForReady`，不初始化任何设计文档；打开后自动生成默认空白Board/Schematic/PCB并改名。 
- 原理图：`lib_Device.search`/`lib_Symbol.getGeometry`选型与几何 → `sch_SourcePrimitiveComponent.add`×12 → `sch_SourcePrimitiveWire.add`写各脚网络 → `sch_SourcePrimitiveWire.remove/add`修USBA屏蔽地标注 → `sch_Document.save` → `sch_Drc.check(true,false,true)`实报32条 → `updateNetLabel`部分修正后仍30条 → 重建30条wire在0.05英寸网格 → `waitForDocsConsistent`重开复验0。 
- PCB：`pcb_Document.importChanges(undefined,true)` → 12器件/37飞线 → `startAutoLayout()` completed →首次`startAutoRouting`真实抛错 → `pcb_PrimitivePolyline.create`画闭合40×36mm轮廓 → 重试获作业`autoroute-3`→completed → `pcb_PrimitivePour.create(...solid)`+`rebuildAllCopperRegions()` → `pcb_Drc.checkDetailed` passed/0。 
- 结果：`pcb_Net.getNetlist()`/`getAllNets()`/`pcb_PrimitiveLine.getAll()`/`pcb_PrimitiveVia.getAll()`；`pcb_3DPreview.getEngineInfo()` webgpu；`getCurrentRenderedAreaImage`；`pcb_ManufactureData.get3DFile/getGerberFile/getBomFile/getPickAndPlaceFile/getNetlistFile`导出。 
- 过程记录：实际嘉立创EDA可见窗口快照（CUA窗口截图）；布线期真实进度3%→50%→81%的连续抓帧。受本机硬件加速窗口/前台限制，无连续一镜到底屏录，不冒充。 
- 视频：新写11句口播，Edge TTS词边界→25组可读字幕→HyperFrames场景+stems+自合成提示音→check→渲染→最终实际抽帧/响度/解码QC。 

## 事实边界

本仓库证明的是“AI Agent可在真实嘉立创EDA中多步完成并复验这个限定范围的原理图/PCB重画任务”。它不等于：原生专有插件的通用能力、所有板都能一次画对、硬件性能/可靠性/量产合格。参考抖音视频只用于拆解节奏，不是DeepSeek/我们的作品；片中从未称使用ChatGPT/Codex。详见根README与`素材来源与许可.md`。
