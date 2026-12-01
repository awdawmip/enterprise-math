// Test harness only. The production Source core has no Node or IO dependency.
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(process.argv[2], 'utf8');
const core = vm.runInNewContext(source + '; ResearchEqualShare;', Object.create(null));
const request = JSON.parse(fs.readFileSync(0, 'utf8'));
try { process.stdout.write(JSON.stringify({ok: core.plan(request)})); }
catch (error) { process.stdout.write(JSON.stringify({error: error.message})); }
