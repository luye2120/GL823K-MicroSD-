let out={t0:new Date().toISOString()}; try{
 const x=600,y=-1490,w=40/0.0254,h=36/0.0254;
 let poly=eda.pcb_MathPolygon.createPolygon([x,y,'L',x+w,y,x+w,y+h,x,y+h,x,y]);
 out.polySource=poly.getSource();
 let p=await eda.pcb_PrimitivePolyline.create('',11,poly,10,false); out.created={id:p.getState_PrimitiveId(),layer:p.getState_Layer(),width:p.getState_LineWidth(),type:p.getState_PrimitiveType(),source:p.getState_Polygon().getSource()};
 out.save=await eda.pcb_Document.save(); await new Promise(r=>setTimeout(r,600)); try{out.zoom=await eda.dmt_EditorControl.zoomToBoardOutline('65af8fa768d1be59@c2ba068b02883c9fd7e3b844c603137c70e728af93abf719bc8d313259eb0b2e');}catch(e){out.zoomErr=String(e)}
}catch(e){out.err=String(e)} out.t1=new Date().toISOString(); return out;
