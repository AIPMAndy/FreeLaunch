(function(root){
'use strict';
const num=(v)=>Number(v);
function calculate(x){
  const keys=['reach','intent','qualified','pay','price','refund','unitCost','fixed','capacity','target'];
  const a=Object.fromEntries(keys.map(k=>[k,num(x[k])]));
  if(keys.some(k=>x[k]===null||x[k]===undefined||String(x[k]).trim()===''||!Number.isFinite(a[k])||a[k]<0))throw Error('请输入有效的非负数字');
  if(['intent','qualified','pay','refund'].some(k=>a[k]>100))throw Error('比例必须在 0–100 之间');
  if(!Number.isInteger(a.capacity)||!Number.isInteger(a.reach))throw Error('人数必须为整数');
  const rate=a.intent/100*a.qualified/100*a.pay/100;
  const expected=a.reach*rate, planned=Math.min(Math.floor(expected+1e-9),a.capacity);
  const gross=planned*a.price, net=gross*(1-a.refund/100), contribution=net-planned*a.unitCost-a.fixed;
  const unitNet=a.price*(1-a.refund/100);
  const needed=a.target===0?0:unitNet>0?Math.ceil(a.target/unitNet):null;
  const requiredReach=needed===0?0:needed!==null&&rate>0?Math.ceil(needed/rate):null;
  return {rate,expected,planned,gross,net,contribution,needed,requiredReach,capacityGap:needed===null?null:Math.max(0,needed-a.capacity)};
}
function csv(rows){return rows.map(row=>row.map(v=>'"'+String(v??'').replace(/^[=+\-@\t\r]/,"'$&").replace(/"/g,'""')+'"').join(',')).join('\r\n');}
const api={calculate,csv};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.FreeLaunch=api;
})(typeof globalThis==='undefined'?this:globalThis);
