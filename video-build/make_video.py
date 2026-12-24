#!/usr/bin/env python3
"""SealedLevy demo video builder — slides (1280x720) + Isaac/Ada narration via tts CLI."""
import os, subprocess, textwrap, json
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "video-build")
W, H = 1280, 720
BG = (7, 17, 31); CARD = (14, 29, 49); GOLD = (240, 185, 11); WHITE = (238, 244, 255)
MUTED = (159, 182, 207); GREEN = (123, 241, 168); RED = (255, 157, 157); LINE = (36, 64, 95)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

def font(p, s): return ImageFont.truetype(p, s)

ISAAC = "avocado_v2:vdc_31875"
ADA = "avocado_v2:qvd_04170"

# (voice, narration, slide_title, slide_lines)  lines: (text, kind) kind in h/b/g/r/m/mono
SEGMENTS = [
 (ISAAC,
  "Every compound knows this fight. The levy list goes round the group chat, and suddenly everybody knows exactly what everybody else paid. Salaries, levy bands, who is struggling, all exposed. I am Isaac Ochagwu Ijachi, and this is SealedLevy, built for the BNB Privacy Hackathon, Zama track. Prove the total. Hide each person's amount.",
  "SealedLevy",
  [("Prove the total. Hide each person's amount.", "g"),
   ("Confidential compound levies & payroll", "b"),
   ("Zama FHE on BNB Smart Chain testnet (chain 97)", "b"),
   ("Built by Isaac Ochagwu Ijachi", "m"),
   ("BNB Privacy Hackathon — Zama Confidential Onchain Finance", "m")]),
 (ADA,
  "Here is how it works. Each person encrypts their amount before it ever leaves their phone. On chain it is an encrypted euint32 under the Zama Protocol. The contract adds ciphertexts together with FHE dot add, so the running total is computed without anyone, not even the contract, seeing a single plaintext amount.",
  "How the confidentiality works",
  [("Amount encrypted client-side  ->  euint32 ciphertext", "b"),
   ("Contract: FHE.add(total, amount)  —  maths on ciphertext", "mono"),
   ("Nobody sees plaintext. Not neighbours. Not the contract.", "g"),
   ("Public: who paid, paid count, timing", "b"),
   ("Encrypted: every amount + the running total", "b")]),
 (ISAAC,
  "This is the live demo. Flat one paid, flat two paid, flat three not yet. Look at the amounts column: masked. A neighbour, a colleague, or anyone reading the chain sees paid or not paid, a receipt for every line, and nothing else. Accountability stays. Exposure goes.",
  "Live demo — public view",
  [("Flat 1      ••••      PAID", "mono"),
   ("Flat 2      ••••      PAID", "mono"),
   ("Flat 3      ••••      NOT YET", "mono"),
   ("Encrypted total:  ••••   (auditor only)", "g"),
   ("ochagwu-001.github.io/ochagwu-sealedlevy", "m")]),
 (ADA,
  "But somebody must reconcile the money. That is selective disclosure. Only the named auditor, using their own wallet through the Zama access control list, can decrypt the amounts and the total: forty, twenty five, sixty, sixty five paid so far. The payer can decrypt only their own line. Nobody else. Nothing is ever made publicly decryptable.",
  "Selective disclosure — auditor view",
  [("Flat 1      40 USDT      PAID", "mono"),
   ("Flat 2      25 USDT      PAID", "mono"),
   ("Flat 3      60 USDT      NOT YET", "mono"),
   ("Auditor total paid: 65 USDT", "g"),
   ("Payer = own amount only · Auditor = amounts + total", "b")]),
 (ISAAC,
  "And this is tested, not just claimed. Six out of six Foundry FHEVM tests pass, including the exact proof that matters: two encrypted payments, forty and twenty five, sum homomorphically, and only the auditor decrypts the total, sixty five. Double payment reverts. The web demo logic passes nine out of nine checks too.",
  "Tested, not just claimed",
  [("forge test  ->  6/6 FHEVM tests PASS", "g"),
   ("Encrypted 40 + 25  ->  auditor decrypts total 65", "b"),
   ("Payer decrypts own 40 only · double-pay reverts", "b"),
   ("npm test  ->  9/9 demo-logic checks PASS", "g"),
   ("Public chain leaks amounts forever. SealedLevy seals them.", "b")]),
 (ADA,
  "One honest note. The contract is compiled and tested, and deployment to BNB Smart Chain testnet is prepared as a single signing step. It still needs Isaac's own testnet wallet and free faucet tBNB, so we claim no contract address until that signature happens. Nothing is faked. That is the standard.",
  "Honest status",
  [("Contract: compiled + 6/6 FHEVM tests", "g"),
   ("Demo: live, labelled demo mode for the on-chain step", "b"),
   ("BSC testnet deploy: ONE signing step prepared (DEPLOY.md)", "b"),
   ("Needs: Isaac's testnet wallet + free faucet tBNB", "r"),
   ("No address or tx hash claimed until deployed.", "g")]),
 (ISAAC,
  "SealedLevy. Real compounds, real payrolls, real privacy, with proof. Try the live demo, read the contract, run the tests. Built by Isaac Ochagwu Ijachi for the BNB Privacy Hackathon, Zama track. Thank you.",
  "SealedLevy",
  [("Prove the total. Hide each person's amount.", "g"),
   ("Live demo: ochagwu-001.github.io/ochagwu-sealedlevy", "b"),
   ("Code: github.com/OCHAGWU-001/ochagwu-sealedlevy", "b"),
   ("Built by Isaac Ochagwu Ijachi", "m"),
   ("BNB Privacy Hackathon — Zama track", "m")]),
]

def slide(i, title, lines):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=GOLD)
    d.rounded_rectangle([70, 90, W - 70, H - 80], radius=24, fill=CARD, outline=LINE, width=2)
    d.text((110, 130), title, font=font(FB, 52), fill=WHITE)
    y = 235
    for text, kind in lines:
        if kind == "g": f, c = font(FB, 33), GREEN
        elif kind == "r": f, c = font(FB, 31), (255, 209, 102)
        elif kind == "m": f, c = font(FR, 27), MUTED
        elif kind == "mono": f, c = font(FM, 34), WHITE
        else: f, c = font(FR, 32), WHITE
        for part in textwrap.wrap(text, width=58):
            d.text((110, y), part, font=f, fill=c); y += 48
        y += 14
    d.text((110, H - 55), "SealedLevy · Isaac Ochagwu Ijachi · BNB Privacy Hackathon — Zama track",
           font=font(FR, 22), fill=MUTED)
    p = os.path.join(BUILD, f"slide{i}.png"); img.save(p); return p

def dur(p):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "json", p])
    return float(json.loads(out)["format"]["duration"])

def main():
    parts = []
    for i, (voice, text, title, lines) in enumerate(SEGMENTS):
        png = slide(i, title, lines)
        mp3 = os.path.join(BUILD, f"seg{i}.mp3")
        if not os.path.exists(mp3):
            subprocess.run(["/opt/hatch/bin/tts", "speak", "--voice", voice, "--language", "en",
                            "--output", mp3, "--text-stdin"], input=text.encode(), check=True)
        d = dur(mp3) + 0.5
        print(i, voice, f"{d:.1f}s", title)
        mp4 = os.path.join(BUILD, f"part{i}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", png, "-i", mp3,
                        "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
                        "-r", "30", "-c:a", "aac", "-b:a", "160k", "-af", "apad",
                        "-t", f"{d:.2f}", mp4], check=True, capture_output=True)
        parts.append(mp4)
    lst = os.path.join(BUILD, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = os.path.join(ROOT, "demo.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c", "copy", out], check=True, capture_output=True)
    print("demo.mp4", f"{dur(out):.1f}s", os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
