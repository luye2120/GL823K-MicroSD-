const pid='c2ba068b02883c9fd7e3b844c603137c70e728af93abf719bc8d313259eb0b2e',sn='GL823K_MicroSD_Core',pn='P1_3V3';
const wires=[
 {net:'5V',line:[[100,540],[82,540]]},{net:'GND',line:[[140,540],[158,540]]},
 {net:'5V',line:[[205,540],[187,540]]},{net:'GND',line:[[245,540],[263,540]]},
 {net:'V3.3',line:[[310,540],[292,540]]},{net:'GND',line:[[350,540],[368,540]]},
 {net:'V3.3',line:[[415,540],[397,540]]},{net:'GND',line:[[455,540],[473,540]]},
 {net:'PMOS',line:[[520,540],[502,540]]},{net:'GND',line:[[560,540],[578,540]]},
 {net:'LED_A',line:[[170,460],[210,460]]},{net:'LED',line:[[250,460],[268,460]]},
 {net:'5V',line:[[340,460],[322,460]]},{net:'PWR_LED',line:[[380,460],[420,460]]},{net:'GND',line:[[460,460],[478,460]]},{net:'V3.3',line:[[130,460],[112,460]]}
]; let out={t0:new Date().toISOString(),ok:0,failed:[],wires:[]};
for(const w of wires){let r=await eda.sch_SourcePrimitiveWire.add({projectId:pid,schematicName:sn,pageName:pn,line:w.line,net:w.net}); if(r?.ok){out.ok++;out.wires.push({id:r.value.primitiveId,net:r.value.net,line:w.line});} else out.failed.push({w,r});}
out.persist=await eda.sch_SourceDocument.waitForPersistReady({projectId:pid}); await new Promise(r=>setTimeout(r,1500)); let nj=JSON.parse(await eda.sch_Netlist.getNetlist('JLCEDA')); out.components=Object.values(nj.components||{}).map(c=>({des:c.props.Designator,name:c.props.Name,pins:Object.fromEntries(Object.entries(c.pinInfoMap||{}).map(([k,v])=>[k,v.name+'→'+v.net]))})); let netMap={}; for(const c of Object.values(nj.components||{})){for(const p of Object.values(c.pinInfoMap||{})){if(p.net)(netMap[p.net]??=[]).push(c.props.Designator+'.'+p.number);}} out.nets=netMap; out.t1=new Date().toISOString(); return out;
