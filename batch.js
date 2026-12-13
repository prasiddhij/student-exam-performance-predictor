"use strict";
const FEATURES=["study_hours_per_week","attendance_percent","previous_sem_cgpa","sleep_hours_per_night","extracurricular"];
let model=null,results=[];
const $=id=>document.getElementById(id);
function parseCSV(text){
  const rows=[];let row=[],cell="",quoted=false;
  for(let i=0;i<text.length;i++){const c=text[i];
    if(c==='"'&&quoted&&text[i+1]==='"'){cell+='"';i++;}
    else if(c==='"'){quoted=!quoted;}
    else if(c===","&&!quoted){row.push(cell);cell="";}
    else if((c==="\n"||c==="\r")&&!quoted){if(c==="\r"&&text[i+1]==="\n")i++;row.push(cell);if(row.some(x=>x.trim()!==""))rows.push(row);row=[];cell="";}
    else cell+=c;
  }
  if(quoted)throw Error("CSV contains an unclosed quoted field.");
  row.push(cell);if(row.some(x=>x.trim()!==""))rows.push(row);
  if(rows.length<2)throw Error("CSV must contain a header and at least one data row.");
  const headers=rows[0].map(x=>x.trim().replace(/^\uFEFF/,""));
  if(new Set(headers).size!==headers.length)throw Error("CSV contains duplicate column names.");
  return rows.slice(1).map((r,i)=>{if(r.length!==headers.length)throw Error("Row "+(i+2)+" has a different number of columns.");return Object.fromEntries(headers.map((h,j)=>[h,(r[j]||"").trim()]));});
}
function predict(row){
 const values=FEATURES.map(k=>Number(row[k]));
 if(FEATURES.some((k,i)=>row[k]===""||!Number.isFinite(values[i])))throw Error("Every required feature must contain a finite number.");
 const ranges=[[0,40],[0,100],[0,10],[0,24],[0,1]];
 values.forEach((v,i)=>{if(v<ranges[i][0]||v>ranges[i][1])throw Error(FEATURES[i]+" is outside its allowed range.");});
 if(![0,1].includes(values[4]))throw Error("extracurricular must be 0 or 1.");
 let sum=0;
 for(const tree of model.trees){let node=0;while(tree.left[node]!==-1){const f=tree.feature[node];node=values[f]<=tree.threshold[node]?tree.left[node]:tree.right[node];}sum+=tree.value[node];}
 return Math.max(0,Math.min(100,sum/model.trees.length));
}
function csvCell(v){return '"'+String(v??"").replace(/"/g,'""')+'"';}
async function initialise(){
 try{const r=await fetch("artifacts/random_forest_model.json",{cache:"no-store"});if(!r.ok)throw Error("Model request failed: HTTP "+r.status);model=await r.json();
 if(model.model_type!=="sklearn.ensemble.RandomForestRegressor"||!Array.isArray(model.trees)||model.trees.length!==model.estimator_count||model.feature_names.join("|")!==FEATURES.join("|"))throw Error("Model artifact has an unexpected schema.");
 $("status").textContent="Model loaded · "+model.estimator_count+" trees. Choose a CSV file.";
 $("run").disabled=false;
 }catch(e){$("status").textContent="Unable to load model: "+e.message;}
}
$("csvFile").addEventListener("change",()=>{$("status").textContent=$("csvFile").files[0]?"File selected. Run batch estimates when ready.":"Choose a CSV file.";});
$("run").addEventListener("click",async()=>{
 const file=$("csvFile").files[0];if(!file)return;
 $("run").disabled=true;
 try{const rows=parseCSV(await file.text());if(rows.length>5000)throw Error("Maximum batch size is 5,000 rows.");
 const output=rows.map((row,i)=>{try{return {...row,predicted_exam_score:Number(predict(row).toFixed(2)),row_status:"ok"};}catch(e){return {...row,predicted_exam_score:"",row_status:"row "+(i+2)+": "+e.message};}});
 results=output;const valid=output.filter(x=>x.row_status==="ok").length;
 $("summary").textContent=valid+" of "+output.length+" rows processed successfully. Invalid rows are retained with an explanatory status.";
 const cols=[...new Set([...Object.keys(rows[0]),"predicted_exam_score","row_status"])];
 $("head").innerHTML="<tr>"+cols.map(x=>"<th>"+escapeHTML(x)+"</th>").join("")+"</tr>";
 $("body").innerHTML=output.slice(0,100).map(r=>"<tr>"+cols.map(c=>"<td>"+escapeHTML(r[c]??"")+"</td>").join("")+"</tr>").join("");
 $("status").textContent="Batch complete. Showing up to 100 rows in the preview.";
 $("download").disabled=false;
 }catch(e){$("status").textContent="Could not process file: "+e.message;}
 finally{$("run").disabled=false;}
});
function escapeHTML(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
$("download").addEventListener("click",()=>{
 if(!results.length)return;const cols=[...new Set([...Object.keys(results[0]),"predicted_exam_score","row_status"])];
 const text=[cols.map(csvCell).join(","),...results.map(r=>cols.map(c=>csvCell(r[c])).join(","))].join("\r\n");
 const url=URL.createObjectURL(new Blob([text],{type:"text/csv;charset=utf-8"}));const a=document.createElement("a");a.href=url;a.download="student-performance-batch-results.csv";a.click();URL.revokeObjectURL(url);
});
initialise();
