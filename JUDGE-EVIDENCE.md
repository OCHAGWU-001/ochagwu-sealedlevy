# Judge evidence — SealedLevy (Zama track)

Built by Isaac Ochagwu Ijachi · BNB Privacy Hackathon · Zama Confidential Onchain Finance

- **60-second demo:** https://ochagwu-001.github.io/ochagwu-sealedlevy/ — seeded
  compound (Flat 1: 40 ✅, Flat 2: 25 ✅, Flat 3: 60 ⏳), amounts masked `••••` in the
  public view; enter demo auditor code `AUDIT-DEMO` for selective disclosure
  (auditor total paid: 65 USDT).
- **Privacy proof (contract):** `contracts/SealedLevy.sol` — `euint32` amounts,
  `FHE.add` encrypted total, ACL grants only to payer (own amount) and auditor
  (amounts + total), `LevyPaid` event carries no amount, nothing publicly decryptable.
  `ZamaMultiChainConfig` targets BSC testnet chain 97 (mainnet 56 ready).
- **Tests, reproducible:**
  - `forge test` → **6/6 pass** on the Zama FHEVM cleartext stack, including
    auditor decrypting the homomorphic total 40 + 25 = 65, payer decrypting only
    their own 40, double-pay revert, zero-auditor revert, owner-only auditor rotation.
  - `npm test` → **9/9 checks** (masking, commitments, tamper-evident receipt chain,
    auditor gate, euint32-range validation).
- **Leak benchmark:** public-chain payment leaks payer, amount and timing forever and
  lets anyone sum the total; SealedLevy leaks only who/when/paid-count — amounts and
  total stay encrypted (table on the demo page).
- **Video:** `demo.mp4` in repo (~3 min, narrated walkthrough of the live demo).
- **Honest blocker:** BSC testnet deployment is **not done yet** — it needs Isaac's own
  testnet wallet signing + free faucet tBNB. Everything is prepared for one step:
  `script/Deploy.s.sol` (chain-97-guarded) + exact commands in `DEPLOY.md`.
  No contract address or tx hash is claimed anywhere until deployment happens.
  The web demo is labelled demo mode for the on-chain step for the same reason.
- **Checklist:** codebase ✅ · website ✅ · docs ✅ · video ✅ · X thread text ✅
  (`X-POST.md`, posting by Isaac) · BSC testnet contract ⏳ one signing step.
