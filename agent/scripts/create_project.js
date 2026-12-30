const t0=new Date().toISOString();
let projectId=undefined, err=null;
try{
 projectId=await eda.dmt_Project.createProject(
  'GL823K MicroSD读卡器重画｜嘉立创EDA AI生态热身赛',
  'GL823K-MicroSD-Redraw-20261226',
  undefined, undefined,
  '嘉立创EDA AI生态热身赛演示：从空白工程开始，参考既有原理图，用嘉立创EDA专业版CLI/Source API重新绘制MicroSD读卡器并逐项复查。原始工程只读。',
  undefined, 'eprj3'
 );
 await new Promise(r=>setTimeout(r,1800));
 var info=projectId?await eda.dmt_Project.getProjectInfo(projectId):null;
}catch(e){err=String(e)}
return {t0,t1:new Date().toISOString(),projectId,err,info};
