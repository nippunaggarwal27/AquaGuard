'use strict';
const Aqua = (() => {
 const levels=['Normal','Caution','Warning','Critical'];
 const rules={ph:[6.5,8.5,.3,0,14],tds:[0,500,100,0,100000],turbidity:[0,5,1,0,10000],temp:[10,35,3,0,100]};
 const names={ph:'pH',tds:'TDS',turbidity:'Turbidity',temp:'Temperature'};
 function validate(r){if(!r||typeof r!=='object')throw Error('Missing reading');for(const [k,[,, ,min,max]] of Object.entries(rules)){if(typeof r[k]!=='number'||!Number.isFinite(r[k])||r[k]<min||r[k]>max)throw Error(`${names[k]} must be between ${min} and ${max}`)}return true}
 function assess(r,history=[]){validate(r);let severity=0,reasons=[];for(const [k,[l,h,m]] of Object.entries(rules)){let v=r[k],s= v<l-m||v>h+m?3:v<l||v>h?2:v>=h-m||(l>0&&v<=l+m)?1:0;severity=Math.max(severity,s);if(s)reasons.push(`${names[k]}: ${levels[s]}`)}const last=[...history.slice(-2),r];if(last.length===3&&last[0].tds<last[1].tds&&last[1].tds<r.tds&&r.tds-last[0].tds>=60&&r.tds>=350){severity=Math.max(severity,1);reasons.push('Rising TDS trend (3 readings)')}return {status:levels[severity],reasons:reasons.length?reasons:['Within illustrative ranges']}}
 function add(rows,input,well='Well A',source='Simulated'){validate(input);if(!['Well A','Well B','Well C'].includes(well))throw Error('Unknown well');if(!['Simulated','Manual / unverified'].includes(source))throw Error('Unknown source');let r={...input,well,source,time:new Date().toISOString(),id:globalThis.crypto?.randomUUID?.()||Date.now()+'-'+Math.random(),ack:false};return {...r,...assess(r,rows.filter(x=>x.well===well&&x.source===source))}}
 function csv(rows){return 'time,well,source,ph,tds,turbidity,temp,status,reasons,acknowledged\n'+rows.map(r=>[r.time,r.well,r.source,r.ph,r.tds,r.turbidity,r.temp,r.status,r.reasons.join('; '),r.ack].map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\n')}
 return {levels,rules,validate,assess,add,csv};
})();
if(typeof module!=='undefined')module.exports=Aqua;
