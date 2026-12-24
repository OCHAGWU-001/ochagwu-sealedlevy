# SealedLevy — demo video script (as recorded in demo.mp4)

Narrators: Isaac (avocado_v2:vdc_31875) and Ada (avocado_v2:qvd_04170), alternating.
Slides built by `video-build/make_video.py` (1280×720). No seed/password shown.

1. **Isaac — hook:** the levy list in the group chat exposes everyone's amount.
   "Prove the total. Hide each person's amount."
2. **Ada — how it works:** client-side encryption → `euint32` → `FHE.add` on
   ciphertext; public = who paid/count/timing, encrypted = amounts + total.
3. **Isaac — live demo, public view:** Flat 1/2 paid, Flat 3 not yet, amounts `••••`.
4. **Ada — selective disclosure:** auditor-only decryption (40/25/60, 65 paid);
   payer sees only their own line; nothing publicly decryptable.
5. **Isaac — proof:** `forge test` 6/6 (auditor decrypts encrypted 40+25=65),
   `npm test` 9/9, double-pay reverts.
6. **Ada — honest status:** compiled + tested; BSC testnet deploy is one prepared
   signing step needing Isaac's wallet + faucet tBNB; no address claimed, nothing faked.
7. **Isaac — close:** live demo + repo links, built by Isaac Ochagwu Ijachi,
   BNB Privacy Hackathon, Zama track.
