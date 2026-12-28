# Evidence｜可复核的软件结果与媒体QC

- `工程验证结果.json`：新工程实际保存后API回查：12器件/50符号引脚位pin map、15网络成员；最终DRC、143Line/9Via/Pour/板框40×36；原理图vs PCB逐脚0差。无本机路径。 
- `最终成片QA.json`：对最终110s成片实际运行FFmpeg/ffprobe的机器结果：两版SHA256、大小、2640帧、解码0错、视频流/音轨hash、EBU主−15.0/无旁白−14.9LUFS、true peak−1.0、无黑场与数字静音、SRT25条QA。它不是主观听审/硬件性能证明。 
- `artifact_manifest.json`：15项主交付（工程6文件+制造导出6文件+QA2文件+SRT）的字节数/SHA256，`tests/test_01...`验证。 
- `public_video_link.json`：2026-12-28对用户最终提供的抖音链接公开元数据核验：作品ID、标题、作者显示名、转码时长110.016s/1080×1920、公开封面哈希与视觉对应；同时如实记录“公开文案含话题/DeepSeek标签，未检出Rocket Power署名，需补”。这是发布状态时间戳，不等于平台审核/官方受理。 
- `screenshots/*.png`：最终成片实际帧。`03_schematic_drc_32.png`可见原理图DRC窗口局部“全部32/警告32”；`04_autoroute_rejected.png`为真实API异常叠层；`06_pcb_drc_passed0.png`是真实PCB DRC页签“全部(0)”及passed标签；`07_native3d_endcard.png`是实际重画的原生3D器件模型+片尾。无其它项目窗口/私人路径。 

公开证据范围：真实制作期原始截图/API JSON/完整带时间戳记录保存在作者本地内部证据存档，含本地路径等不发公网。公开仓库提供经冻结的汇总数据、实际工程/导出与可运行离线测试。原旧工程/参考视频/未授权长音频/字体/手册不在此。
