'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const generator = process.argv[2] || path.resolve(__dirname, '../../../../research_checks/R5_F8_REBUILD_20261202_695bbd77.js');
const source = fs.readFileSync(generator, 'utf8');
const data = Function(source + ';return verify();')();
assert.equal(data.metrics.centerHash, '98597812f7c6616acc3294bdc55273ad13f2604f43dabb057aaab9fb41e8cdf8');
const lower = 25845652773852463277015040000n;
const upper = 58182461585441404127941754880n;
const ids = [18, 24, 17, 82, 34];
const abs = value => value < 0n ? -value : value;
const intervalsMeet = (x, y) => abs(x - y) <= lower;
const minimumSeparator = ids.slice(1).map(() => Infinity);
const rowsByExcluded = {};
const restricted = [];
for (const [price, ...centers] of data.counts) {
    const five = ids.map(id => centers[id]);
    const disjoint = five.slice(1).flatMap((center, index) => {
        if (intervalsMeet(center, five[0])) return [];
        minimumSeparator[index] = Math.min(minimumSeparator[index], price);
        return [ids[index + 1]];
    });
    const compatible = five.filter(center => intervalsMeet(center, five[0]));
    const left = compatible.reduce((a,b) => a > b ? a : b) * 2n - lower;
    const right = compatible.reduce((a,b) => a < b ? a : b) * 2n + lower;
    assert.ok(left <= right, 'Pairwise anchor neighbors need one joint scalar at ' + price);
    assert.deepEqual(ids.filter((id, i) => abs(left - 2n * five[i]) > lower), disjoint);
    (rowsByExcluded[disjoint.join(',') || 'none'] ||= []).push(price);
    restricted.push({price, centers:five.map(String), answer:String(left), excluded:disjoint});
}
const ranges = pairs => pairs.flatMap(([a,b]) => Array.from({length:b-a+1}, (_,i)=>a+i));
assert.deepEqual(rowsByExcluded, {
    '24':[215], '17':[214], '24,17':ranges([[216,221]]),
    '82':ranges([[223,290]]), '34':ranges([[296,312]]),
    none:ranges([[222,222],[291,295],[313,314]])
});
assert.deepEqual(minimumSeparator, [215,214,223,296]);
const byPrice = Object.fromEntries(data.counts.map(([k,...centers])=>[k,centers]));
function separateClasses(price, coordinate) {
    const classes = [0,1,2,3].map(() => new Set());
    byPrice[price].forEach((center,id)=>classes[coordinate(id)].add(center));
    assert.ok(classes.every(group=>group.size === 1));
    const unique = classes.map(group=>[...group][0]);
    for (let i=0;i<4;i++) for (let j=0;j<i;j++) assert.ok(abs(unique[i]-unique[j])>=upper);
}
separateClasses(223, id=>Math.floor(id/64));
separateClasses(296, id=>Math.floor(id/16)%4);
let lowPairs = 0;
for (let block=0;block<256;block+=16) {
    for (let i=block;i<block+16;i++) for (let j=block;j<i;j++) {
        assert.ok(abs(byPrice[216][i]-byPrice[216][j])>=upper);
        assert.ok([214,215].some(k=>abs(byPrice[k][i]-byPrice[k][j])>=upper));
        lowPairs++;
    }
}
assert.equal(lowPairs, 1920);
const result = {center_sha256:data.metrics.centerHash, physical_queries:restricted.length,
    minimum_separator:minimumSeparator, counts_by_excluded:Object.fromEntries(Object.entries(rowsByExcluded).map(([k,v])=>[k,v.length])),
    tested_low_pairs:lowPairs, certificate_sha256:crypto.createHash('sha256').update(JSON.stringify(restricted)).digest('hex')};
console.log(JSON.stringify(process.argv.includes('--rows') ? {result,rows:restricted} : result));
