const assert = require('assert');
const m = require('../core.js');

let n = 0;
function check(name, fn) { fn(); n++; console.log('  ok -', name); }

check('exports present', () => {
  ['mask', 'commitment', 'validateRow', 'receiptChain', 'summarise', 'auditorReveal', 'leakComparison']
    .forEach(k => assert.strictEqual(typeof m[k], 'function', k));
});

const rows = [
  { flat: 'Flat 1', amount: 40, paid: true, salt: 'a' },
  { flat: 'Flat 2', amount: 25, paid: true, salt: 'b' },
  { flat: 'Flat 3', amount: 60, paid: false, salt: 'c' }
];
const s = m.summarise(rows);

check('totals: total 125, paidTotal 65, paid 2/3', () => {
  assert.strictEqual(s.total, 125);
  assert.strictEqual(s.paidTotal, 65);
  assert.strictEqual(s.paid, 2);
  assert.strictEqual(s.unpaid, 1);
  assert.strictEqual(s.count, 3);
});

check('public view masks every amount', () => {
  s.publicView.forEach(r => assert.strictEqual(r.amount, '••••'));
  assert.ok(!JSON.stringify(s.publicView).includes('40'));
  assert.ok(!JSON.stringify(s.publicView).includes('60'));
});

check('commitments are stable and amount-sensitive', () => {
  assert.strictEqual(m.commitment('Flat 1', 40, 'a'), m.commitment('Flat 1', 40, 'a'));
  assert.notStrictEqual(m.commitment('Flat 1', 40, 'a'), m.commitment('Flat 1', 41, 'a'));
});

check('receipt chain is tamper-evident', () => {
  const before = m.receiptChain(rows);
  const edited = rows.map((r, i) => i === 0 ? { ...r, amount: 41 } : r);
  const after = m.receiptChain(edited);
  assert.notStrictEqual(before[0], after[0]);
  assert.notStrictEqual(before[2], after[2]); // later receipts break too
});

check('auditor reveal requires the code', () => {
  assert.strictEqual(m.auditorReveal(rows, 'bad').ok, false);
  assert.strictEqual(m.auditorReveal(rows, '').ok, false);
  const r = m.auditorReveal(rows, 'AUDIT-DEMO');
  assert.strictEqual(r.ok, true);
  assert.strictEqual(r.paidTotal, 65);
  assert.deepStrictEqual(r.rows.map(x => x.amount), [40, 25, 60]);
});

check('validation rejects bad rows', () => {
  assert.strictEqual(m.validateRow({ flat: '', amount: 10 }).ok, false);
  assert.strictEqual(m.validateRow({ flat: 'Flat 9', amount: 0 }).ok, false);
  assert.strictEqual(m.validateRow({ flat: 'Flat 9', amount: -5 }).ok, false);
  assert.strictEqual(m.validateRow({ flat: 'Flat 9', amount: 4294967296 }).ok, false); // > euint32
  assert.strictEqual(m.validateRow({ flat: ' Flat 9 ', amount: '30', paid: true }).ok, true);
});

check('empty ledger summarises to zero', () => {
  const e = m.summarise([]);
  assert.strictEqual(e.total, 0);
  assert.deepStrictEqual(e.publicView, []);
});

check('leak comparison covers amounts and total', () => {
  const fields = m.leakComparison().map(x => x.field);
  assert.ok(fields.includes('Each amount'));
  assert.ok(fields.includes('Running total'));
});

console.log(`sealedlevy JS assertions PASS (${n} checks)`);
