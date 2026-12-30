# 嘉立创EDA AI 重画实录：从空白工程到 GL823K MicroSD 读卡器

**统一参赛话题：`#嘉立创EDA AI生态热身赛`**  
**建议赛道：AI Agent 赛道（Agent Workflow / 实际案例演示）**  
**AI模型厂商：DeepSeek（深度求索）**；本次由 DeepSeek Harness 中的 DeepSeek 模型通过嘉立创EDA专业版 CLI / Source API 执行。未使用/冒充 OpenAI、ChatGPT 或 Codex。

> **仓库状态（2026-12-30 审核整改后更新）**：公开仓库 <https://github.com/luye2120/GL823K-MicroSD->。最初审核反馈“README说明核心AI脚本未公开，且未保留公开仓库连续开发记录”。我们已**开放全部43个实际执行过的Agent动作JS脚本和43份对应原始CLI返回**到[`agent/`](agent/README.md)（含来源/脱敏/SHA-256清单）；它们是2026-12-26重画时实际运行的调用代码，不是事后补写的替代品。同时删除此前“脚本仅内部审计、不公开”的说明。详细整改与限界见[`审核整改说明.md`](审核整改说明.md)。 
>
> **历史不能伪造**：真实本地制作/截图为2026-12-26 22:00–22:15；GitHub仓库由用户于2026-12-28创建，此前没有公开commit/PR。2026-12-28的真实提交是GitHub初始提交+4个增量提交，2026-12-30审核整改又公开源码/更新说明（真实提交数见GitHub提交页）。**没有把历史提交倒签到12-26，没有空提交或伪造连续远程历史；因此“从启动起公开可追溯”的历史缺口仍如实存在，需主办方认定。** 
>
> 主片已公开在抖音，见下方视频表与`video/上传链接.txt`；无旁白备用版未单独发布。公开页当前可见文案未检出配乐署名，须尽快补CC BY4.0署名（见下）。历史/提交状态详见[docs/提交前核对.md](docs/提交前核对.md)。

![项目封面：我把嘉立创EDA交给AI，从0重画GL823K MicroSD读卡器](docs/images/cover.png)

## 这是什么

一个真实案例：让AI Agent在**真实嘉立创EDA专业版 V4.1.128**中，从**新建空白独立 `.eprj3` 工程**开始，重新画一块可编辑的 **GL823K MicroSD 读卡器最小原型**，并把实际过程剪成 **110 秒竖屏比赛演示片**。它展示的是 Agent 如何查库选型、落符号、按引脚建网表、面对真实DRC警告修复、导入PCB、自动布局、因缺板框被拒后补画重来、自动布线、铺GND铜、复验、导出与说明边界。

这是一份 **AI Agent 工作流实证**，不是已打包发布的插件/SDK产品，也没有把“使用嘉立创EDA生态”冒充成“属于工具生态赛道”。模型厂商为DeepSeek；Edge TTS仅是配音工具。

## 30秒看结果（均已留证据）

- 新工程：**12 个真实库器件、1 张单页原理图、15 个网络、50 个符号引脚位**；BOM 8种料合计12颗。GL823K pin8 `PMOS`→卡座VDD + 去耦；DP/DM↔USB-A；VDD/VDDA→3.3V；USB VCC→5V；卡D0–D3/CMD/CLK逐脚连接。 
- **真实问题1**：首轮原理图 DRC 实报 **32 条 `NETOBJECTONGRID` 警告**。定位自动标注未落栅格；中间修正一次仍有30条，最终**重建到0.05英寸网格的标注/走线**，重开复验返回 `[]`，UI致命错误0/错误0/警告0。没有关闭规则检查。 
- 导入PCB：12器件、15网络、**37条飞线**；自动布局作业完成。 
- **真实问题2**：没有板框时第一次 `startAutoRouting` 直接报“自动布线作业启动失败（引擎拒绝或画布未就绪）”，未生成作业号。然后实际在Board Outline层11画 **40.000×36.000mm闭合矩形**，重试得作业`autoroute-3`并完成。 
- 最终：**143段走线（顶层128/底层15）、9个过孔、飞线0、GND顶层实心铺铜重灌**；`pcb_Drc.checkDetailed` **state=passed,totalCount=0**，Clearance/Physical/Differential Pair/Connection/Netlist等**八组均0**。 
- 导出：带器件模型的STEP（11.4MB）、Gerber ZIP（14项，CRC通过）、BOM XLSX/CSV、坐标CSV、JLCEDA Netlist。 
- **证据边界**：没有打样、焊接、上电、插卡；没有实测读写速度、兼容性、供电/温升、SI/PI/EMC/可靠性；丝印/封装/可装配性未做量产级签核。**DRC0只是软件规则结果，不等于硬件验证/可量产**。

## 演示视频

| 版本 | 公开链接 |
|---|---|
| **配音配乐版（主片，已发布）** | **抖音公开链接：<https://v.douyin.com/7rHjJvAn0hQ/>**（也见`video/上传链接.txt`、`evidence/public_video_link.json`） |
| 无旁白配乐版，同视频流 | 未单独发布：本地110s备用；可放说明/置顶评论/Release或日后补传 |

两版都是 **1080×1920 / 24fps / 2640帧 / H.264 High + AAC-LC 48k stereo**；主版实测−15.0 LUFS、真峰值−1.0 dBFS，无旁白−14.9 LUFS、真峰值−1.0 dBFS；FFmpeg全解码exit0/0错误字节、无黑段、无≥0.35s数字静音。两版共用同一解码后视频流SHA-256 `cdf70a66…a8738e`。字幕SRT共25条。 

**公开页元数据核对（2026-12-28）**：短链解析作品ID `7723631289894456586`，公开标题“把嘉立创EDA交给AI：从空白工程绘制读卡器”，作者显示名“莫奈的午后花园”，公开转码时长110.016s、尺寸1080×1920；公开封面与交付成片0.3s封面帧一致，是本次重画片而非参考片。公开文案含 `#嘉立创EDAAI生态热身赛 #嘉立创eda #嘉立创eda设计 #deepseek #deepseekharness` 及标题。**公开文案当前未出现“Rocket Power”/Kevin MacLeod署名，须在抖音编辑作品文案或置顶评论补充下方CC BY4.0完整署名；本仓库仓库文本已署名不替代发布页署名。**

- 主版成片SHA-256 `283d662201e140ad947d72ede3c353bf7065811c114363a783ba8c68554a8e98`；无旁白 `03032ee1f6ec99f34ab571302d3d903f70ad1428f779b2d64d55aaaeaf19e06e`。
- 发布时完整保留本README与视频文案/话题中的 **#嘉立创EDA AI生态热身赛**，并保留音乐署名（见文末）。 
- 视频是本次**真实嘉立创EDA窗口快照序列 + 真实API日志**的剪辑，**不是连续原始屏录**。自动布线进度3%→50%→81%→100%来自实际运行中抓取的窗口，不是后期伪造进度条。实际制作从22:00:05到约22:14:57（UTC+8，约15分钟），110s是剪辑节奏，不是实时耗时声明。 

## 关键画面（均为最终成片实际帧）

| 开场钩子：真实重画3D预览 | 真实32条DRC警告 | 第一次自动布线被拒 |
|---|---|---|
| ![开场](evidence/screenshots/01_poster.png) | ![32条DRC警告](evidence/screenshots/03_schematic_drc_32.png) | ![自动布线实际异常](evidence/screenshots/04_autoroute_rejected.png) |

| 143走线+铺铜 | PCB DRC全部0 | 原生3D片尾 |
|---|---|---|
| ![布线铺铜](evidence/screenshots/05_route_and_pour.png) | ![DRC passed 0](evidence/screenshots/06_pcb_drc_passed0.png) | ![原生3D](evidence/screenshots/07_native3d_endcard.png) |

## 仓库里有什么

```text
├─ agent/                            # 审核整改开放：43个实际JS动作源码+43份原始返回+来源清单（见agent/README.md）
├─ hardware/GL823K_MicroSD_Redraw/   # 可直接用嘉立创EDA专业版打开的独立.eprj3文件夹
│  ├─ *.eprj3 (manifest)             #   板名 GL823K_MicroSD_Reader / Schematic GL823K_MicroSD_Core / P1_3V3 / PCB
│  ├─ sch/.../P1_3V3.esch2           #   实际保存的单页原理图
│  └─ pcb/GL823K_MicroSD_PCB.epcb2   #   实际保存的PCB（143线、9孔、GND top pour、板框）
├─ manufacturing/                     # 软件真实导出的STEP、Gerber zip、BOM xlsx/csv、坐标csv、JLCEDA网表
├─ evidence/                          # 工程验证结果.json、最终成片QA.json、真实成片关键帧、SHA-256清单
├─ video/GL823K_Redraw_110s_字幕.srt  # 25条与原片烧录同源的字幕
├─ tests/                             # 4个离线可运行测试模块（17个用例，仅Python标准库）
├─ test_results/unittest_run.txt      # 本次真实运行：Ran 17 tests … OK
├─ docs/                              # 提交前核对、素材许可、AI模型/流程、立项目标完成情况简述
├─ 目标验收表.md                      # 已验证/未验证目标、证据、建议权重与状态
└─ 立项目标完成情况简述.md            # 可直接用于提交表的草稿
```

**仍不放进公开仓库**：原用户私有旧工程、参考抖音作者的原视频/音轨、其它项目截图、与本次运行无关的私人信息、未获再分发许可的数据手册/字体/大体积wav/MP4。成片视频作为公开平台链接。`evidence/artifact_manifest.json`冻结了工程/制造导出/QA/SRT共15项的字节数与SHA-256；`.gitattributes`用`-text`保护这些文件换行不改哈希。**本次重画实际运行的API脚本及返回已经公开**：`agent/scripts/`与`agent/raw_returns/`，脱敏只涉及本机绝对目录、一个团队UUID字段，核心调用、参数、错误和返回数据均保留，见`agent/provenance.json`。

## 三个可运行测试案例

要求：Python 3.12（标准库，无pip依赖、无网络、无需安装嘉立创EDA）。在仓库根目录执行：

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

实测输出已存[`test_results/unittest_run.txt`](test_results/unittest_run.txt)：**Ran 17 tests in 0.783s — OK**。

1. `tests/test_01_project_and_artifacts.py`（3用例）：artifact SHA-256全部一致；新`.eprj3` manifest是单Boards/Schematic/Page/PCB命名、`created_at=2026-12-26 22:00:05`、folder格式、从空白重画描述；原理图/PCB编译源真实存在、非空、头记录合法。 
2. `tests/test_02_netlist_and_bom.py`（4用例）：12设计号/50引脚位；与冻结的as-built金标`expected_netlist.json`逐脚一致（仅J1.9有意NC）；15网成员精确集合（PMOS=`C5.1,J1.4,U1.8`等）；BOM8料12颗与网表制造商料号一致。 
3. `tests/test_03_manufacturing_and_delivery_qc.py`（5用例）：Gerber ZIP CRC/14项/顶底层+板框+钻孔；STEP>10MB、EasyEDA Pro生成、≥30个实体；XLSX/Pos可读12条；两版成片记录同视频流/2640帧/110s/解码0错/无黑场低静音/峰值≤−1；SRT25条单调无重叠/哈希匹配。

测试是对**实际导出数据与成片QC记录**的离线回归，不是在CI中重新调用嘉立创EDA、不是硬件测试、不代表官方得分。详细见[tests/README.md](tests/README.md)。

## 我怎样做的（真实流程，不是“一句话生成”）

1. 用嘉立创EDA官方CLI打开可见编辑器会话，`dmt_Project.createProject(..., format='eprj3')`新建并打开空白工程；`sch_SourcePrimitiveComponent.add`从实际器件库放GL823K/XKTF-N02-G/USB-07与阻容LED。
2. `sch_SourcePrimitiveWire.add`按引脚写网络，`sch_Netlist.getNetlist("JLCEDA")`回读；对J1.9调用`setNoConnect`。 
3. `sch_Drc.check(true,false,true)`首检32条警告→读原始规则`NETOBJECTONGRID`→重定位/重画到网格→重开再查0。 
4. `pcb_Document.importChanges(undefined,true)`导入；`startAutoLayout()`→completed。第一次`startAutoRouting`实际异常；`pcb_PrimitivePolyline.create('',11,poly,10,false)`画板框；重试获`autoroute-3`→completed；`pcb_PrimitivePour.create("GND",TOP,...,"solid")`+`rebuildAllCopperRegions()`重灌；`pcb_Drc.checkDetailed` passed0。 
5. `openPcb3DPreview`/`getCurrentRenderedAreaImage`得到真实原生WebGPU3D；`pcb_ManufactureData.get3DFile/getGerberFile/getBomFile/getPickAndPlaceFile/getNetlistFile`导出。 
6. 组装事实实证片：HyperFrames0.9.77 11场+25条字幕；Edge TTS zh-CN-YunxiNeural+42%重写11句并实测词边界；配乐CC BY4.0新节选110s+原创低电平自合成提示音；HyperFrames最终`check --json` ok=true、0error、仅1条同轨字幕密度warning。 

更细的公开版记录见[docs/AI模型与执行说明.md](docs/AI模型与执行说明.md)、[docs/制作过程_公开版.md](docs/制作过程_公开版.md)。**完整动作源码与逐次原始API返回现已在[agent/README.md](agent/README.md)公开**；其中只把本机绝对目录/一个团队UUID替换为占位符，并用`provenance.json`记录原文件/公开文件哈希。原重画运行43个JS+43个返回都可直接查看。

## 怎样打开/检查工程

- 用嘉立创EDA专业版（本次V4.1.128）`文件 → 打开工程`指向`hardware/GL823K_MicroSD_Redraw`（文件夹式.eprj3）。如果版本较新，打开后仅做只读查看；不同版本可能升级格式，别覆盖唯一交付副本。 
- 离线验证不用装EDA：直接运行上面unittest，或`Get-FileHash -Algorithm SHA256`对照`evidence/artifact_manifest.json`。 
- **实际运行的AI操作脚本与原始返回已公开**：`agent/scripts/`43个JS、`agent/raw_returns/`43个JSON外层包装，含选型、DRC报错修复、布线被拒重试等真实参数/返回。仅脱敏本机绝对路径、一个团队UUID字段；未删除调用逻辑或错误。`tests/test_04_agent_source_provenance.py`校验这86个文件与关键数值。复现范围与限制见[docs/复现与证据范围.md](docs/复现与证据范围.md)。

## 已实现 / 未实现

- 已实现：独立的真实新工程；可编辑原理图+PCB；软件DRC0与飞线0；可读制造导出；原始窗口过程证据；110s比赛演示片；4模块17用例离线测试通过；**所报AI Agent的43个实际动作源码/43份原始返回公开**；统一参赛话题与品牌露出。 
- 未实现：打样/上电/读卡性能/兼容/可靠性/SI/PI/EMC/结构装配签核；第三方CAM/DFM受理；可通用安装的EDA插件/SDK/Skill产品；从项目启动即公开的连续GitHub历史与社区试用反馈。本项目是模型经DeepSeek Harness发出的实际一次性动作脚本实证，不是开源模型权重/通用Agent框架。 
- **本次交付的定位是比赛演示候选，不是官方已受理作品，不保证获奖；报名提交请以官方最新页面为准。**

## 许可与署名

- 仓库根`LICENSE`保留项目创建时已有的 **Apache License 2.0**（由GitHub仓库初始化）。它只覆盖原创代码/测试/文档，不覆盖第三方软件、器件库、商标、手册、字体、参考视频或音乐录音；详见`docs/素材来源与许可.md`。 
- 第三方器件库、嘉立创EDA软件、HarmonyOS字体、荣耀/其他商标归各自权利人；数据手册标注All rights reserved/Confidential，未再分发；本仓库不含第三方参考视频或字体二进制。
- **配乐必须随发布保留署名**：  
  “Rocket Power” Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 License, https://creativecommons.org/licenses/by/4.0/ 。本片用原曲开头110s，新做旁白/音乐/提示音混音与响度处理；不改旋律、不声称原创。 
- 参考：用户分享的抖音作者“栀子花开”公开视频仅作节奏分析，未用其画面/音轨/文案；赛事规则见[嘉立创EDA AI生态热身赛官方活动页](https://oshwhub.com/activities/ai-hardware-tool-ecosystem)。更细见[docs/素材来源与许可.md](docs/素材来源与许可.md)。
