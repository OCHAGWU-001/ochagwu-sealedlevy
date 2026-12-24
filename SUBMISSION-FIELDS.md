# SealedLevy — HackQuest submission fields (exact values)

HackQuest draft setup ID: `31185a4c-116b-4d7f-a818-9d9d2caf00cb` (30%, NOT submitted)
Hackathon: BNB Privacy Hackathon · Deadline: 15 Jan 2027, 23:59 UTC

| Field | Value |
|---|---|
| Project name | SealedLevy |
| Track | Zama — Confidential Onchain Finance |
| Tagline | Prove the total. Hide each person's amount. |
| Builder | Isaac Ochagwu Ijachi |
| GitHub repo | https://github.com/OCHAGWU-001/ochagwu-sealedlevy |
| Website / live demo | https://ochagwu-001.github.io/ochagwu-sealedlevy/ |
| Demo video | https://github.com/OCHAGWU-001/ochagwu-sealedlevy/blob/main/demo.mp4 (also upload the file itself if HackQuest asks for a file/YouTube link) |
| X thread | https://x.com/OCHAGWU001/status/2136037239377592599 (live Thu 24 Dec 2026, without video attached — X upload failed) |
| Wallet (public address, only if the form asks) | 0xbfbb669fE893Ba9AcB4F35a292831cA984A74269 |
| Contract address (BSC testnet, chain 97) | `0xb27D4f67D085Dd9633809656A4Ff76A52A5407Fe` — https://testnet.bscscan.com/address/0xb27D4f67D085Dd9633809656A4Ff76A52A5407Fe — deploy tx https://testnet.bscscan.com/tx/0x5bfc00c587b9949f0c0c892dd0150046b5b6980295d32933558110a12ab99e60 (block 150318080, auditor = deployer) |
| Tech stack | Solidity 0.8.24, Zama Protocol FHEVM (@fhevm/solidity 0.14.9, ZamaMultiChainConfig), Foundry, vanilla JS/HTML, GitHub Pages, BNB Smart Chain testnet (chain 97) |

## Description (paste as-is)

SealedLevy is confidential compound levies and payroll for the Zama Confidential
Onchain Finance track, built by Isaac Ochagwu Ijachi.

The problem: compounds, estates, cooperatives and small employers collect levies and
run payroll in group chats and spreadsheets, where everyone sees everyone's amount —
and moving that to a public chain would publish every amount forever. Accountability
shouldn't cost privacy.

The solution: each amount is submitted as a Zama FHE encrypted value (euint32) on BNB
Smart Chain. The SealedLevy contract (ZamaMultiChainConfig, BSC testnet chain 97)
adds ciphertexts homomorphically with FHE.add into an encrypted running total without
ever seeing plaintext. Public: payer address, paid flag, paid count, timing — enough
for accountability. Encrypted: every amount and the total. Selective disclosure via
the Zama ACL: the payer can decrypt only their own amount; the named auditor can
decrypt amounts and the total to reconcile; nobody else can, and nothing is made
publicly decryptable. The contract is a ledger, not custody — it holds no funds;
settlement (e.g. confidential cUSDT) is a separate step.

Proof: the contract compiles (Solc 0.8.24) and passes 6/6 Foundry FHEVM tests,
including two encrypted payments (40 + 25) summing homomorphically with only the
auditor decrypting the total (65), payer-only decryption of their own amount, and
double-payment reverting. The web demo logic passes 9/9 JS checks. Live demo:
https://ochagwu-001.github.io/ochagwu-sealedlevy/ (public view with masked amounts,
auditor reveal with demo code AUDIT-DEMO). Code:
https://github.com/OCHAGWU-001/ochagwu-sealedlevy

Honest status: LIVE on BSC testnet (chain 97) — contract
0xb27D4f67D085Dd9633809656A4Ff76A52A5407Fe, deploy tx
0x5bfc00c587b9949f0c0c892dd0150046b5b6980295d32933558110a12ab99e60, block 150318080,
auditor = deployer, verified on-chain 24 Dec 2026. Nothing is faked.

## Exact remaining blockers before submitting

1. ~~Isaac signs the BSC testnet deployment~~ DONE 24 Dec 2026 — contract + tx above,
   README/demo/this file updated. Add contract address to the HackQuest form.
2. ~~Post the X thread~~ DONE Thu 24 Dec 2026: https://x.com/OCHAGWU001/status/2136037239377592599 (without video attached — X upload failed). Paste this URL into HackQuest form.
3. Confirm on HackQuest how many entries per person/team are allowed before
   submitting multiple projects (not stated on public pages).
4. Submit the HackQuest draft before 15 Jan 2027, 23:59 UTC.


Video note Thu 24 Dec 2026: use https://github.com/OCHAGWU-001/ochagwu-sealedlevy/blob/main/demo.mp4 (demo.mp4 in GitHub repo). YouTube upload failed file attach, held.
