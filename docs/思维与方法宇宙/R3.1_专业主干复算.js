// R3.1 合成形式反例及分数复算；非实证，不读取个人数据。
function runChecks(){
 const result={};function eq(name,a,b){if(typeof a==="number"&&typeof b==="number"?Math.abs(a-b)>1e-9:JSON.stringify(a)!==JSON.stringify(b))throw Error(name+": "+JSON.stringify(a)+" != "+JSON.stringify(b));result[name]=a}
 const booleans=[false,true];const truth=booleans.flatMap(p=>booleans.map(q=>[p,q,!p||q,q||!p,!q||p]));eq("contrapositive",truth.every(row=>row[2]===row[3]),true);eq("converse_counterexample",truth.some(row=>row[2]!==row[4]),true);
 eq("bayes_cognition",90/(90+990),1/12);
 eq("organization_coordination",[4,10].map(n=>n*(n-1)/2),[6,45]);eq("organization_good_outputs",[6-1,10-4],[5,6]);eq("organization_capacity",Math.min(100,25),25);
 const graph=(edges,removed)=>{const unseen=new Set([0,1,2,3,4].filter(x=>x!==removed));const sizes=[];while(unseen.size){const todo=[unseen.values().next().value];let n=0;while(todo.length){const v=todo.pop();if(!unseen.delete(v))continue;n++;for(const [a,b] of edges){if(a===v&&unseen.has(b))todo.push(b);if(b===v&&unseen.has(a))todo.push(a)}}sizes.push(n)}return sizes.sort((a,b)=>a-b)};
 eq("system_density",2*4/(5*4),.4);eq("system_star",graph([[0,1],[0,2],[0,3],[0,4]],0),[1,1,1,1]);eq("system_path",graph([[0,1],[1,2],[2,3],[3,4]],2),[2,2]);eq("system_local_derivative",[-1,0,1].map(x=>1-3*x*x),[-2,1,-2]);
 function propagate(threshold){let active=[true,false,false,false],counts=[];for(let t=0;t<4;t++){counts.push(active.filter(Boolean).length);active=active.map((v,i)=>v||[active[i-1],active[i+1]].filter(Boolean).length>=threshold)}return counts}eq("system_local_threshold_1",propagate(1),[1,2,3,4]);eq("system_local_threshold_2",propagate(2),[1,1,1,1]);
 eq("causal_crude",36/100-74/100,-.38);eq("causal_standardized",.5*(9/10-72/90)+.5*(27/90-2/10),.1);
 const selected=[[0,0],[0,1],[1,0],[1,1]].filter(([x,y])=>x||y);eq("causal_collider",[1,0].map(x=>selected.filter(([a,b])=>a===x&&b===1).length/selected.filter(([a])=>a===x).length),[.5,1]);
 const p=(100-10)/3,p2=(100+5)/3;eq("economy_equilibria",[p,100-2*p,p2,100-2*p2],[30,40,35,30]);eq("economy_nominal",(12*11+22*5)/200-1,.21);eq("economy_real",(10*11+20*5)/200-1,.05);
 eq("finance_profit",100-60,40);eq("finance_operating_cash",10-60,-50);eq("finance_ending_cash",50+10-60,0);eq("finance_equity",90-0,50+40);eq("finance_bank_initial",100-100,0);
 const npv=r=>-100+60/(1+r)+60/(1+r)**2;eq("finance_npv_sign",[npv(.05)>0,npv(.2)<0],[true,true]);eq("finance_leverage",[10,-10].map(x=>(x-5)/20),[.25,-.75]);
 eq("formal_conditional",(.8*.01)/(.8*.01+.05*.99),.008/.0575);eq("formal_sampling_bias",Array.from({length:10000},()=>3).reduce((a,b)=>a+b,0)/10000-1,2);eq("formal_linear_solution",[2+3,2-3],[5,-1]);
 const scores=[[96,92,94,89,95,93,90,96],[96,93,94,90,95,94,90,96],[96,94,94,92,95,94,91,96],[97,93,94,92,95,95,90,97],[96,93,94,92,95,94,92,96],[96,94,89,91,95,94,91,96]];
 eq("score_means",scores.map(a=>a.reduce((s,v)=>s+v,0)/a.length),[93.125,93.5,94,94.125,94,93.25]);
 return result
}
console.log(JSON.stringify(runChecks(), null, 2));
