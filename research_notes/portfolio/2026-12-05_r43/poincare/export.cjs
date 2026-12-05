// Enumerate the published forest-normalized two-tetrahedron inputs without changing their geometry.
const fs = require('node:fs');
const crypto = require('node:crypto');
const path = require('node:path');
const input = process.argv[2] || path.resolve(__dirname, '../../../portable_direct/2026-12-03_r4_p3r_global_root_sumset_e4b1ad7c_check.js');
const source = fs.readFileSync(input, 'utf8');
const digest = crypto.createHash('sha1').update('blob '+Buffer.byteLength(source)+'\0'+source).digest('hex');
if (digest !== 'bf73f3c6354be65469c914c15d37f44840f3fc84') throw Error('frozen census source mismatch');
const start = source.indexOf('    for(const p of [2,3,5]){counts.branchPrimeChecks++');
const end = source.indexOf('\n  }\n }\n}\nfunction gen', start);
if (start < 0 || end < 0) throw Error('frozen census hook missing');
const systems = [], systemIDs = new Map(), branches = new Map(), examples = {};
function system(rows, n) {
  // Sign changes, repeated equations and a zero-equals-zero row preserve all integer and modular answers.
  const normalized = new Set();
  for (const row of rows) {
    const first = row.find(x => x !== 0);
    if (first !== undefined) normalized.add((first > 0 ? row : row.map(x => -x)).join(','));
  }
  const repr = [...normalized].sort();
  const key = n + ':' + repr.join('/');
  if (!systemIDs.has(key)) {
    systemIDs.set(key, systems.length);
    systems.push([n, repr.map(row => row.split(',').map(Number))]);
  }
  return systemIDs.get(key);
}
function record(A, b, J, oc, rootD, glue, octagon, quadMask, labels) {
  const baseRows = A.map((r,i) => r.concat(b[i]));
  const base = system(baseRows, J.length);
  const roots = rootD.map(row => system([...baseRows, [...J.map(j => row[j]), 2-row[oc]]], J.length));
  for (const [i, id] of roots.entries()) {
    if (!(id in examples)) examples[id] = {glue, octagon, quadMask, labels:labels[i]};
  }
  const key = [base,...roots.sort((x,y) => x-y)].join(',');
  branches.set(key, 1+(branches.get(key)||0));
}
const modified = (source.slice(0,start)+'    record(A,b,J,oc,rootD,glue,o,mask,R);'+source.slice(end))
  .replace('console.log(JSON.stringify(check(),null,2));','check();');
new Function('record', modified)(record);
process.stdout.write(JSON.stringify({systems, examples, branches:[...branches].map(([key,count])=>[key.split(',').map(Number),count])}));
