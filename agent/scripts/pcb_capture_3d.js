const out={t0:new Date().toISOString()}; try{
 const tab='65af8fa768d1be59@c2ba068b02883c9fd7e3b844c603137c70e728af93abf719bc8d313259eb0b2e';
 out.saved=await eda.pcb_Document.save();
 const ptab=await eda.dmt_EditorControl.openPcb3DPreview(tab); out.ptab=ptab; out.ready=await eda.dmt_EditorControl.waitForDocumentReady(ptab,60000); await new Promise(r=>setTimeout(r,5000));
 try{out.info=await eda.pcb_3DPreview.getEngineInfo();}catch(e){out.infoErr=String(e)}
 const blob=await eda.dmt_EditorControl.getCurrentRenderedAreaImage(ptab); out.blob=blob?{size:blob.size,type:blob.type}:null;
 if(blob){const buf=new Uint8Array(await blob.arrayBuffer()); let s=''; for(let i=0;i<buf.length;i+=0x8000)s+=String.fromCharCode(...buf.subarray(i,i+0x8000)); out.b64=btoa(s);}
}catch(e){out.err=String(e)} out.t1=new Date().toISOString(); return out;
