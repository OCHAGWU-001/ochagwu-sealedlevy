# Deploy SealedLevy to BNB Smart Chain testnet (chainId 97)

**Status: NOT deployed yet.** The contract compiles and passes 6/6 Foundry FHEVM tests
(see README). Deployment is **one signing step by Isaac Ochagwu Ijachi** with his own
testnet wallet. Nobody else can or should do this step, and no private key or seed
phrase is ever shared, pasted into chat, or committed to this repo.

## What Isaac needs (5 minutes, free)

1. A wallet on **BNB Smart Chain testnet** (chainId 97). Add the network in the wallet
   if it is not there: RPC `https://data-seed-prebsc-1-s1.bnbchain.org:8545/`,
   chainId `97`, symbol `tBNB`, explorer `https://testnet.bscscan.com`.
2. Free testnet gas: claim tBNB from the official faucet
   <https://www.bnbchain.org/en/testnet-faucet> to the wallet's **public address**.
   (Testnet tBNB has no monetary value. Never pay anyone for it.)
3. Decide the **auditor public address** — the one address allowed to decrypt amounts
   and the total. It can be a second address Isaac controls. Only the public address
   is needed here.

## Exact deploy commands (run locally by Isaac)

```bash
git clone https://github.com/OCHAGWU-001/ochagwu-sealedlevy.git
cd ochagwu-sealedlevy
npm install            # Zama FHEVM dependencies (@fhevm/solidity, @fhevm/forge, encrypted-types)
forge test             # expect: 6 passed, 0 failed

# Public auditor address only — never a private key in an env var or file:
export AUDITOR_ADDRESS=0xYourAuditorPublicAddress

forge script script/Deploy.s.sol:DeploySealedLevy \
  --rpc-url https://data-seed-prebsc-1-s1.bnbchain.org:8545/ \
  --broadcast \
  --interactive
```

`--interactive` makes Foundry prompt for the deployer key **locally in Isaac's own
terminal** at signing time; the key is never written to this repo. Alternatives Isaac
may prefer: `--account <name>` with a Foundry keystore he created himself
(`cast wallet import`), or `--ledger` for a hardware wallet.

The script refuses to run on any chain other than 97 and prints the deployed address.

## Immediately after deploying

1. Copy the printed contract address and the deployment transaction hash from
   <https://testnet.bscscan.com> (search the deployer address).
2. Update, in the same commit:
   - `README.md` — replace the "not deployed" status with address + tx + explorer link.
   - `index.html` — replace the demo-mode banner text with the live contract address.
   - `SUBMISSION-FIELDS.md` / HackQuest entry — add contract address + explorer link.
3. Smoke-test one `payLevy` from a second testnet address (encrypt the amount with the
   Zama SDK `bscTestnet` preset, chain 97), confirm `hasPaid` flips to `true` and
   `paidCount` increments on the explorer, and confirm the amount is **not** readable
   publicly while the auditor can decrypt the total.

## Safety rules

- Testnet only. This contract records levies and holds no funds; do not send real
  assets to it.
- Never enter a seed phrase or private key into a website, chat, or this repo.
- If a faucet or RPC page asks for a seed phrase, it is a scam — close it.
