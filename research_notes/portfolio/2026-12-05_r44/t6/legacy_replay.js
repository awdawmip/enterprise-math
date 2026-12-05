// Reuse the pinned larger-filter numerical method with the Q17 side orders supplied on the CLI.
'use strict';
const fs = require('fs');
const crypto = require('crypto');
const [path, sideA, sideB] = process.argv.slice(2);
if (!path || !sideA || !sideB) throw new Error('usage: node legacy_replay.js original.js sideA sideB');
const source = fs.readFileSync(path);
const blob = crypto.createHash('sha1').update('blob ' + source.length + '\0').update(source).digest('hex');
if (blob !== '206db8f9258ae84ff96a201e2b275695ab3b75f3') throw new Error('wrong original source');
const qa = Number(sideA), qb = Number(sideB);
if (![qa,qb].every(v=>Number.isInteger(v) && v>=4 && v<=13) || qa+qb!==17) throw new Error('invalid Q17 split');
const solve = Function(source.toString()+'\nreturn solve;')();
const result = solve(qa,qb,Infinity);
if (!result.stats.complete || result.stats.polynomials!==13**6) throw new Error('unfinished join');
delete result.elapsedMs;
process.stdout.write(JSON.stringify(result,null,2)+'\n');
