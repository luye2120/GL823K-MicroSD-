# 可编辑硬件工程

`GL823K_MicroSD_Redraw/`是嘉立创EDA专业版V4.1.128保存后的文件夹式`.eprj3`（manifest +编译源）。

- 打开方式：嘉立创EDA专业版→文件→打开工程→选择该文件夹（或选其manifest `.eprj3` 文件，按客户端提示）。先另存副本，避免不同版本升级改写唯一交付。 
- `GL823K_MicroSD_Redraw/*.eprj3`是JSON manifest；`sch/GL823K_MicroSD_Core/P1_3V3.esch2`是单页原理图461,754B；`pcb/GL823K_MicroSD_PCB.epcb2`是PCB379,405B；`panel/`空面板、ecfg设置和intro说明为EDA自动生成配套。 
- 本工程是依据用户提供的旧工程拓扑，用AI在**新建独立工程**重画的单页最小原型：12器件（12个实际库器件、15网络、50符号引脚位）；不是把旧`.eprj2`直接改名或换皮。旧工程/旧截图不在repo。 
- PCB实际最终：12器件封装、53铜焊盘（J1同号GND多焊盘）、143段Line（顶层128/底层15）、9Via、顶层`GND_TOP_PLANE` solid GND铜、BoardOutline层11闭合矩形40.000×36.000mm、飞线0、DRC passed0。 
- **设计边界**：未打样/上电/实测；未做硬件EMC/SI/结构签核；自动布局后部分丝印方向/位置不美观；J1 pin9有意No-Connect；这是展示AI Agent工作流的软件原型，不可直接主张可读卡/可量产。 
- `evidence/artifact_manifest.json`冻结本目录每个文件SHA-256；`tests/test_01...`可离线验证，用Git提交时`.gitattributes`禁止对这些源文件做换行归一化。 
