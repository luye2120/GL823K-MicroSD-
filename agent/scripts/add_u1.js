const pid='c2ba068b02883c9fd7e3b844c603137c70e728af93abf719bc8d313259eb0b2e',sn='GL823K_MicroSD_Core',pn='P1_3V3';
let out={t0:new Date().toISOString()};
try{
 const res=await eda.sch_SourcePrimitiveComponent.add({projectId:pid,schematicName:sn,pageName:pn,libraryUuid:'0819f05c4eef4c71ace90d822a990e87',name:'GL823K-HCY04',x:360,y:650,designator:'U1',rotation:0,mirror:false});
 out.add=res; if(!res?.ok) throw new Error('add failed '+JSON.stringify(res));
 out.persist=await eda.sch_SourceDocument.waitForPersistReady({projectId:pid});
 out.get=await eda.sch_SourcePrimitiveComponent.get({projectId:pid,schematicName:sn,pageName:pn,primitiveId:res.value.primitiveId});
 out.pins=await eda.sch_SourcePin.getGeometry({projectId:pid,schematicName:sn,pageName:pn,primitiveId:res.value.primitiveId});
}catch(e){out.error=String(e)}
out.t1=new Date().toISOString(); return out;
