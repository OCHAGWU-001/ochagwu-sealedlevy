# SealedLevy — X intro thread (FINAL, ready to post)

Post as a thread from @OCHAGWU001. Attach `demo.mp4` to post 1.
Handles: @BNBCHAIN (hackathon organiser) and @zama (Zama's current official handle,
renamed from @zama_fhe — verified via web search 24 Dec 2026).

---

**1/**
🔒 Introducing SealedLevy for the @BNBCHAIN Privacy Hackathon — Zama track.

Prove the total. Hide each person's amount.

Confidential compound levies & payroll with @zama FHE on BNB Smart Chain testnet.

▶️ Live demo: https://ochagwu-001.github.io/ochagwu-sealedlevy/

**2/**
The problem: compounds & small employers collect levies/payroll in group chats and spreadsheets — everyone sees everyone's amount. Put it on a public chain and it's visible forever.

Accountability shouldn't cost privacy. 🧵

**3/**
How SealedLevy fixes it:
🔐 Each amount = encrypted euint32 (Zama Protocol)
➕ Contract adds ciphertexts (FHE.add) — never sees plaintext
👀 Public: who paid + paid count
🗝️ Auditor-only decryption of amounts + total (Zama ACL)

**4/**
Tested, not just claimed ✅
• forge test: 6/6 FHEVM tests — encrypted 40 + 25, only the auditor decrypts total 65
• npm test: 9/9
• Double-pay reverts, nothing publicly decryptable

Code: https://github.com/OCHAGWU-001/ochagwu-sealedlevy

**5/**
Honest status: contract compiled + tested, demo live, BSC testnet deployment prepared as ONE signing step (my testnet wallet + free faucet tBNB). No address claimed until deployed — nothing faked.

Built by Isaac Ochagwu Ijachi 🇳🇬
@BNBCHAIN @zama
