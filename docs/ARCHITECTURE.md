# SealedLevy architecture

Built by **Isaac Ochagwu Ijachi** for the BNB Privacy Hackathon — Zama
"Confidential Onchain Finance" track.

## The job

A compound, estate, cooperative or small employer collects a levy / runs payroll.
Everyone must be able to verify the collection is honest — who has paid, how many
have paid, and that the total is right — without publishing each person's amount
(salaries and levy bands are sensitive; on a public chain they would be visible
forever).

**Prove the total. Hide each person's amount.**

## Components

| Piece | File | Role |
|---|---|---|
| FHE contract | `contracts/SealedLevy.sol` | Encrypted amounts (`euint32`), homomorphic total, ACL selective disclosure |
| Deploy script | `script/Deploy.s.sol` | One-signing-step BSC testnet (97) deployment, chain-guarded |
| FHEVM tests | `test/SealedLevy.t.sol` | 6 Foundry tests on the Zama cleartext stack |
| Web demo | `index.html` + `core.js` | Public-vs-auditor flow in the browser (labelled demo mode until deployed) |
| JS tests | `tests/test.js` | Masking, commitments, receipt chain, auditor gate |

## Privacy model

- **Encrypted:** every individual amount; the running total. Stored as Zama
  `euint32` handles; the contract only ever adds ciphertexts (`FHE.add`).
- **Public:** payer address, `hasPaid` flag, `paidCount`, timing, contract address,
  and the `LevyPaid` event (which deliberately carries no amount).
- **Decryption (Zama ACL):** payer → own amount; the named auditor → each amount and
  the total; nobody else. Nothing is made publicly decryptable.
- **Network config:** `ZamaMultiChainConfig` from `@fhevm/solidity` 0.14.9 selects the
  coprocessor config by chainId — BSC testnet 97 today, BSC mainnet 56 when the Zama
  Protocol goes live there, with no contract rewrite.

## Flow

1. Payer encrypts their amount client-side (Zama SDK, `bscTestnet` preset) bound to
   the contract and their address, producing `externalEuint32` + input proof.
2. `payLevy(encAmount, proof)` verifies/imports it (`FHE.fromExternal`), stores the
   handle, adds it to the encrypted total, and sets ACL grants
   (`allowThis`, `allow(payer)`, `allow(auditor)`).
3. Anyone reads `hasPaid` / `paidCount` for accountability. Amounts stay sealed.
4. Auditor decrypts amounts/total with their own wallet (selective disclosure) and
   reconciles against bank/settlement records off-chain.

## Honest limits

- **Not yet deployed to BSC testnet.** Deployment needs Isaac's own testnet wallet
  signing + free faucet tBNB — see `DEPLOY.md`. No address/tx is claimed until then.
- **Demo page is demo mode** for the on-chain step: it models masking, the auditor
  gate and receipt chaining locally; it is not cryptography and sends no transaction.
  Wiring the page to the deployed contract via the Zama SDK (encrypt + user-decrypt)
  is the immediate post-deploy step.
- **Ledger, not custody:** the contract records levies and holds no funds. Settlement
  (e.g. a confidential cUSDT transfer) is separate, by design.
- **One levy round per deployment** (one `payLevy` per address). A round id is the
  obvious extension; redeploying per round is the simple operational pattern today.
- **Auditor trust:** the auditor can decrypt amounts — that is the point of selective
  disclosure, so the auditor must be chosen carefully. Rotating the auditor does not
  revoke ACL grants already given to the previous auditor.
- **Metadata still public:** who paid and when. Amount confidentiality is the scope.
- FHE proves the maths on submitted numbers; it cannot prove an off-chain declared
  amount was the "correct" levy for that flat.

## Verification

```bash
npm install && npm test     # demo logic: masking, receipts, auditor gate
forge test                  # FHE contract: 6/6 on the Zama FHEVM cleartext stack
```

The FHEVM tests include the end-to-end proof that matters: two encrypted payments
(40 and 25) sum homomorphically and **only the auditor** decrypts the total, 65;
the payer decrypts only their own 40; double-payment reverts.
