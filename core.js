/*
 * SealedLevy demo core — Isaac Ochagwu Ijachi
 *
 * HONEST DEMO MODE: this file models the *shape* of the confidential flow in the
 * browser (masked public view, auditor-only reveal, receipt chain). It is NOT
 * cryptography and it does NOT talk to a chain. The real confidentiality comes
 * from contracts/SealedLevy.sol: amounts are `euint32` ciphertexts under the
 * Zama Protocol, added homomorphically, and decryptable only through the Zama
 * ACL (payer = own amount, auditor = amounts + total). No transaction hash or
 * contract address is ever fabricated here.
 */
(function (g) {
  'use strict';

  var AUDITOR_DEMO_CODE = 'AUDIT-DEMO';

  function mask() {
    return '••••';
  }

  // Demo-only commitment fingerprint (FNV-1a). On-chain, the euint32 handle
  // itself is the commitment; this just lets the public view show a stable,
  // amount-free reference per line.
  function commitment(name, amount, salt) {
    var h = 2166136261;
    var s = String(name) + '|' + String(amount) + '|' + String(salt || 'demo');
    for (var i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return '0x' + ('0000000' + (h >>> 0).toString(16)).slice(-8);
  }

  function validateRow(row) {
    if (!row || !String(row.flat || '').trim()) return { ok: false, error: 'Flat / staff name is required' };
    var amount = Number(row.amount);
    if (!Number.isFinite(amount) || amount <= 0) return { ok: false, error: 'Amount must be a positive number' };
    if (amount > 4294967295) return { ok: false, error: 'Amount exceeds euint32 range' };
    return { ok: true, row: { flat: String(row.flat).trim(), amount: amount, paid: !!row.paid, salt: row.salt || 'demo' } };
  }

  // Hash-chained receipt ids: each receipt binds the previous one, so quietly
  // editing or dropping a line breaks every later receipt (tamper evidence for
  // the demo ledger; on-chain the event log + ACL handles play this role).
  function receiptChain(rows) {
    var prev = '0x00000000';
    return rows.map(function (r, i) {
      var id = commitment(prev + '|' + i, r.flat, commitment(r.flat, r.amount, r.salt));
      prev = id;
      return id;
    });
  }

  function summarise(rows) {
    rows = rows || [];
    var receipts = receiptChain(rows);
    var paidRows = rows.filter(function (r) { return r.paid; });
    return {
      count: rows.length,
      paid: paidRows.length,
      unpaid: rows.length - paidRows.length,
      // Auditor-only figures (never shown in the public view):
      total: rows.reduce(function (a, r) { return a + Number(r.amount || 0); }, 0),
      paidTotal: paidRows.reduce(function (a, r) { return a + Number(r.amount || 0); }, 0),
      // What a neighbour / colleague / block explorer sees:
      publicView: rows.map(function (r, i) {
        return {
          flat: r.flat,
          paid: !!r.paid,
          amount: mask(),
          commitment: commitment(r.flat, r.amount, r.salt),
          receipt: receipts[i]
        };
      })
    };
  }

  // Selective disclosure, demo edition. On-chain there is no shared code: the
  // auditor decrypts with their own wallet through the Zama ACL grant.
  function auditorReveal(rows, code) {
    if (code !== AUDITOR_DEMO_CODE) return { ok: false, error: 'Wrong auditor code — amounts stay sealed' };
    var s = summarise(rows);
    return {
      ok: true,
      rows: (rows || []).map(function (r) { return { flat: r.flat, amount: Number(r.amount), paid: !!r.paid }; }),
      total: s.total,
      paidTotal: s.paidTotal
    };
  }

  // What leaks today vs. what SealedLevy seals (for the judge-facing table).
  function leakComparison() {
    return [
      { field: 'Who paid', publicChain: 'Visible forever', sealedLevy: 'Visible (accountability)' },
      { field: 'Paid / not paid', publicChain: 'Visible', sealedLevy: 'Visible (accountability)' },
      { field: 'Each amount', publicChain: 'Visible forever', sealedLevy: 'Encrypted euint32 — payer + auditor only' },
      { field: 'Running total', publicChain: 'Anyone can sum it', sealedLevy: 'Encrypted — auditor only' },
      { field: 'Salary / levy differences', publicChain: 'Exposed to everyone', sealedLevy: 'Sealed' }
    ];
  }

  g.SealedLevy = {
    mask: mask,
    commitment: commitment,
    validateRow: validateRow,
    receiptChain: receiptChain,
    summarise: summarise,
    auditorReveal: auditorReveal,
    leakComparison: leakComparison,
    AUDITOR_DEMO_CODE: AUDITOR_DEMO_CODE
  };
  if (typeof module !== 'undefined') module.exports = g.SealedLevy;
})(typeof window !== 'undefined' ? window : globalThis);
