const pid='c2ba068b02883c9fd7e3b844c603137c70e728af93abf719bc8d313259eb0b2e',sn='GL823K_MicroSD_Core',pn='P1_3V3',lib='0819f05c4eef4c71ace90d822a990e87';
const specs=[
 {designator:'C1',name:'CL31A106KAHNNNE',x:120,y:540,properties:{Name:'10uF'}},
 {designator:'C2',name:'CC0805KRX7R9BB104',x:225,y:540,properties:{Name:'100nF'}},
 {designator:'C3',name:'CL31A106KAHNNNE',x:330,y:540,properties:{Name:'10uF'}},
 {designator:'C4',name:'CC0805KRX7R9BB104',x:435,y:540,properties:{Name:'100nF'}},
 {designator:'C5',name:'CC0805KRX7R9BB104',x:540,y:540,properties:{Name:'100nF'}},
 {designator:'R1',name:'0603WAF1001T5E',x:230,y:460,properties:{Name:'1k'}},
 {designator:'R2',name:'0603WAF1001T5E',x:360,y:460,properties:{Name:'1k'}},
 {designator:'LED1',name:'17-21/GHC-XS1T2M/3T',x:440,y:465,properties:{Name:'LED_PWR'}},
 {designator:'LED2',name:'17-21/GHC-XS1T2M/3T',x:150,y:465,properties:{Name:'LED_ACT'}}
]; let out={t0:new Date().toISOString(),items:[]};
for(const s of specs){try{let r=await eda.sch_SourcePrimitiveComponent.add({projectId:pid,schematicName:sn,pageName:pn,libraryUuid:lib,name:s.name,x:s.x,y:s.y,designator:s.designator,rotation:0,mirror:false,properties:s.properties}); let item={des:s.designator,r}; if(r?.ok){item.pins=await eda.sch_SourcePin.getGeometry({projectId:pid,schematicName:sn,pageName:pn,primitiveId:r.value.primitiveId});} out.items.push(item);}catch(e){out.items.push({des:s.designator,error:String(e)})}}
try{out.persist=await eda.sch_SourceDocument.waitForPersistReady({projectId:pid}); await new Promise(r=>setTimeout(r,1500)); let nl=await eda.sch_Netlist.getNetlist('JLCEDA'); let j=JSON.parse(nl); out.components=Object.values(j.components||{}).map(c=>({des:c.props.Designator,name:c.props.Name,fp:c.props.FootprintName,mpn:c.props['Manufacturer Part'],pins:Object.keys(c.pinInfoMap||{}).length}));}catch(e){out.checkErr=String(e)} out.t1=new Date().toISOString(); return out;
