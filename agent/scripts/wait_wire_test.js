const pid='c2ba068b02883c9fd7e3b844c603137c70e728af93abf719bc8d313259eb0b2e',sn='GL823K_MicroSD_Core',pn='P1_3V3'; let out={t0:new Date().toISOString()};
try{
 let r=await eda.sch_SourcePrimitiveWire.add({projectId:pid,schematicName:sn,pageName:pn,line:[[310,685],[294,685]],net:'GND'}); out.wire=r; if(!r?.ok) throw new Error('wire '+JSON.stringify(r));
 out.persist=await eda.sch_SourceDocument.waitForPersistReady({projectId:pid}); await new Promise(r=>setTimeout(r,1500));
 let nl=await eda.sch_Netlist.getNetlist('JLCEDA'); let j=JSON.parse(nl); let comp=Object.values(j.components||{}).find(c=>c.props?.Designator==='U1'); out.u1=comp?{pin1:comp.pinInfoMap['1'],pin2:comp.pinInfoMap['2']}:null; out.comps=Object.keys(j.components||{}).length; out.netlistLen=nl.length;
}catch(e){out.error=String(e)} out.t1=new Date().toISOString(); return out;
