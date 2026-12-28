# 制造/设计导出（软件产物，不是量产权包）

均由本次嘉立创EDA专业版4.1.128`pcb_ManufactureData`真实导出后保存；未上传订单、未生成打样许可。

| 文件 | 实际内容/结构 |
|---|---|
| `GL823K_MicroSD_Redraw_3D.step` | 装配体模式含Component Model/Via/Silkscreen/Wires；11,418,749B；开头`Designed by EasyEDA Pro`；`MANIFOLD_SOLID_BREP`≥30；ISO-10303-21正常结束。它比旧工程的仅板体STEP更完整，但未第三方CAD审。 |
| `GL823K_MicroSD_Redraw_Gerber.zip` | 14项：TopLayer/BottomLayer(GTL/GBL)、Top/Bottom Silkscreen(GTO/GBO)、Top/Bottom SolderMask(GTS/GBS)、TopPasteMask(GTP)、BoardOutline(GKO)、DocumentLayer(GDL)、DrillDrawing(GDD)、PTH_Through.drl、NPTH_Through.drl、PTH_Through_Via.drl、`PCB下单必读.txt`。实际只含Top Paste，无Bottom Paste/Assembly，未据此声称全装配资料。Python zipfile CRC test通过；未提交下单/第三方DFM审核。 |
| `GL823K_MicroSD_Redraw_BOM.xlsx/.csv` | 8种料合计12颗；Designator与netlist匹配；CSV为EasyEDA导出的UTF-16 TSV（测试用utf-16解码并按tab读）。 |
| `GL823K_MicroSD_Redraw_Pos.csv` | UTF-16 TSV；12个设计号；Layer均为T(顶层)；含Mid X/Y等坐标（仅导出数据，未上机贴片）。 |
| `GL823K_MicroSD_Redraw_Netlist.txt` | 实际为UTF-8 JSON（虽扩展.txt）；JLCEDA导出；12器件的props与pinInfoMap；15个命名网络；projectId与QA记录一致。 |

**重要**：制造导出是设计交付，不是制造签核；下单前需工程师核实库存/封装/规格（例如新MicroSD封装GND焊盘、LED值命名等）、丝印朝向、叠层/阻抗/DFM等。 

复测：在仓库根目录运行`python -m unittest discover -s tests -p "test_*.py" -v`。ZIP条目检查与`evidence/artifact_manifest.json`哈希为真实数据；未对Gerber做独立第三方渲染或签核。
