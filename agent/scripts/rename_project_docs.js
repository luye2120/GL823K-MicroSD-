const out={}; const pid='c2ba068b02883c9fd7e3b844c603137c70e728af93abf719bc8d313259eb0b2e';
let boards=await eda.dmt_Board.getAllBoardsInfo(); out.before=boards; out.boardRename=await eda.dmt_Board.modifyBoardName('Board1','GL823K_MicroSD_Reader'); await new Promise(r=>setTimeout(r,700));
if(!(await eda.dmt_Project.waitForReady(pid,45000))) out.ready1=false;
let schs=await eda.dmt_Schematic.getAllSchematicsInfo(); let sch=schs[0]; out.sch=sch;
try{out.renameSch=await eda.dmt_Schematic.modifySchematicName(sch.uuid,'GL823K_MicroSD_Core');}catch(e){out.renameSchErr=String(e)}
await new Promise(r=>setTimeout(r,600)); if(!(await eda.dmt_Project.waitForReady(pid,45000))) out.ready2=false;
let pages=await eda.dmt_Schematic.getAllSchematicPagesInfo(); out.pageBefore=pages[0].title||pages[0].name;
try{out.renamePage=await eda.dmt_Schematic.modifySchematicPageName(pages[0].uuid,'P1_3V3');}catch(e){out.renamePageErr=String(e)}
await new Promise(r=>setTimeout(r,700)); if(!(await eda.dmt_Project.waitForReady(pid,45000))) out.ready3=false;
let pcbs=await eda.dmt_Pcb.getAllPcbsInfo(); out.pcb0=pcbs[0]; try{out.renamePcb=await eda.dmt_Pcb.modifyPcbName(pcbs[0].uuid,'GL823K_MicroSD_PCB');}catch(e){out.renamePcbErr=String(e)}
await new Promise(r=>setTimeout(r,700)); out.after={boards:await eda.dmt_Board.getAllBoardsInfo(),schs:await eda.dmt_Schematic.getAllSchematicsInfo(),pages:await eda.dmt_Schematic.getAllSchematicPagesInfo(),pcbs:await eda.dmt_Pcb.getAllPcbsInfo()}; return out;
