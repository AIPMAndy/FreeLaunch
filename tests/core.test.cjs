const assert=require('node:assert/strict'),{calculate,csv}=require('../core.js');
const x={reach:1000,intent:10,qualified:60,pay:20,price:400,refund:5,unitCost:100,fixed:500,capacity:30,target:10000};
const r=calculate(x);assert.equal(r.planned,12);assert.equal(r.gross,4800);assert.equal(r.net,4560);assert.equal(r.contribution,2860);assert.equal(r.needed,27);assert.equal(r.capacityGap,0);
assert.equal(calculate({...x,capacity:2}).planned,2);assert.equal(calculate({...x,capacity:2}).capacityGap,25);
assert.equal(calculate({...x,pay:0}).requiredReach,null);assert.equal(calculate({...x,refund:100}).needed,null);assert.equal(calculate({...x,target:0,pay:0}).requiredReach,0);
assert.throws(()=>calculate({...x,refund:101}));assert.throws(()=>calculate({...x,reach:-1}));assert.throws(()=>calculate({...x,price:''}));assert.throws(()=>calculate({...x,capacity:1.5}));assert.equal(csv([['=cmd','a,b','a"b']]),`"'=cmd","a,b","a""b"`);console.log('PASS: 14 assertions (scenario, capacity, edge cases, invalid values, CSV)');
