# 🔒 SealedLevy — Prove the total. Hide each person's amount.

**Built by Isaac Ochagwu Ijachi** for the **BNB Privacy Hackathon** — Zama
"Confidential Onchain Finance" track.

- 🌐 **Live demo:** https://ochagwu-001.github.io/ochagwu-sealedlevy/
- 🎬 **Demo video:** [`demo.mp4`](demo.mp4) (~3 minutes)
- 📐 **Architecture & privacy model:** [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)
- 🚀 **Deploy to BSC testnet (one signing step):** [`DEPLOY.md`](DEPLOY.md)

## The problem

Compounds, estates, cooperatives and small employers collect levies and run payroll.
Everyone needs proof the collection is honest — who paid, how many paid, the total is
right — but nobody should have to publish their exact amount. On a public chain today,
every amount would be visible forever. In a chat group or spreadsheet, there is no
verifiable proof at all.

## The solution

SealedLevy records each levy as a **Zama FHE encrypted amount (`euint32`)** on BNB
Smart Chain. The contract adds ciphertexts homomorphically (`FHE.add`) into an
encrypted running total without ever seeing plaintext:

- **Public (accountability):** payer address, paid flag, paid count, timing.
- **Encrypted (privacy):** every amount and the total.
- **Selective disclosure (Zama ACL):** the payer can decrypt only their own amount;
  the named auditor can decrypt amounts + total to reconcile. Nobody else can.
  Amounts are never made publicly decryptable.

The contract is a **ledger, not custody** — it holds no funds; settlement (e.g.
confidential cUSDT) is a separate step.

## Honest status

| Piece | Status |
|---|---|
| FHE contract `contracts/SealedLevy.sol` (`ZamaMultiChainConfig`, BSC testnet chain 97) | ✅ Compiles (Solc 0.8.24) |
| Foundry FHEVM tests | ✅ **6/6 pass** — incl. auditor decrypting encrypted total 40 + 25 = 65 |
| Web demo (public vs auditor view, masked amounts, receipt chain) | ✅ Live, labelled demo mode for the on-chain step |
| JS tests | ✅ 9/9 checks (`npm test`) |
| Demo video | ✅ `demo.mp4` in this repo |
| **BSC testnet deployment** | ✅ **LIVE** — contract [`0xb27D4f67D085Dd9633809656A4Ff76A52A5407Fe`](https://testnet.bscscan.com/address/0xb27D4f67D085Dd9633809656A4Ff76A52A5407Fe), deploy tx [`0x5bfc00c587b9949f0c0c892dd0150046b5b6980295d32933558110a12ab99e60`](https://testnet.bscscan.com/tx/0x5bfc00c587b9949f0c0c892dd0150046b5b6980295d32933558110a12ab99e60), block 150318080, auditor = deployer `0x0629F4076E00449AF927cA4Dd8A7DB3039c11db7`, verified on-chain 24 Dec 2026. |

## Run it yourself

```bash
npm install        # @fhevm/solidity 0.14.9, @fhevm/forge 0.14.1, encrypted-types 0.0.4, forge-std
npm test           # demo logic tests
npm start          # serve the demo at http://localhost:8080
forge test         # FHE contract tests (needs Foundry: https://getfoundry.sh)
```

Demo auditor code on the web page: `AUDIT-DEMO` (demo only — on-chain, the auditor
decrypts with their own wallet via the Zama ACL; there is no shared code).

## Stack

Solidity 0.8.24 · Zama Protocol FHEVM (`@fhevm/solidity` 0.14.9,
`ZamaMultiChainConfig` — BSC testnet 97 / mainnet 56) · Foundry · vanilla JS/HTML
(no build step, GitHub Pages) · BNB Smart Chain testnet.

## Safety

No seed phrase, private key, PIN, BVN or NIN is ever requested by this app or repo.
Testnet only until audited. Amounts in the demo are sample data.

— Isaac Ochagwu Ijachi
