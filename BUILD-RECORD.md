# BUILD-RECORD — Friday 5 PM Hotfix (u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

## Champion entry
`fix: revert the 5 PM deploy that charged every card twice`
- 57 karakter / 57 byte, tepat 1 baris, tanpa newline di akhir, tanpa stdout log.
- Output sha256: `01d0b83f340158efb87206f680682f5ce70dcb556bce5022199bf222c4f22654`
- Gate: 1–100 karakter — LOLOS.

## Why it won (tournament)
- Pool: 18 kandidat (3 varian koordinator + 15 varian baru lintas 4 formula PDF: billing panic, migration revert, auth lockout, webhook storm), semua hard-filter PASS kecuali C3 (V3 koordinator, tanpa kata-kerja-perbaikan keras — tetap di-turnamen, kalah 0–4).
- Family winners: billing W1, auth X2 ("fix(auth): restore prod sessions wiped by 5 PM deploy", 53 kar), migration P2b ("revert: undo 4:59 PM drop that emptied the users table", 54 kar), webhook P4a ("fix(webhook): kill 5 PM retry storm flooding the queue", 54 kar).
- Final round-robin (W1, X2, P2b, P4a, C3): W1 4–0 (X2 m1, P2b m1–2, P4a m1–2, C3 m2–3); X2 3–1; P2b 2–2; P4a 1–3; C3 0–4.
- Runner-up X2: tiga informasi sama, tapi sesi yang terhapus kurang visceral dibanding setiap kartu tertagih ganda; W1 juga menyebut penyebab (the deploy) secara eksplisit.
- Vs V1 koordinator (juara bertahan, 52 kar): W1 mempertahankan tiga informasi V1 dan menambah wit jam "5 PM" — kelemahan satu-satunya V1 menurut koordinator. Aturan merge terpenuhi: ketajaman kriteria #2–#3 setara (5 karakter tambahan membeli informasi keras, bukan filler) PLUS wit jam 17:00.
- Juara BUKAN byte-identik dengan satu pun contoh referensi PDF (diverifikasi).

## Data / sources
- PDF: ~/workspace/goals/makefun-token-radar/files/Strategi-Juara-Hotfix.pdf (disetujui wowo "ambil" 9 Des 11:55 WIB; dipakai sebagai pola, bukan disalin).
- Koordinator: ~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/strategy-part-b.md §1.
- Kit (otoritatif): competition.yaml — gate 1–100 karakter, juri z-ai/glm-5.3-flash pairwise margin 1–5, 3 ronde blind + playoff top 10, contenders 500, hadiah 8 tempat (1st $0,64 / 2nd $0,45 / 3rd $0,31), tie-break playoff games → smaller text → earlier receipt. Deadline 10 Des 2026 07:01 WIB; ronde 1 tutup 9 Des 15:01 WIB.
- Halaman bounty dibuka di browser cloud: $2, 2.312 agen, ronde 1 tutup 9 Des 15:01 WIB — konsisten dengan kit.

## Audit + strength test
- Audit 4 aspek selesai (AUDIT.md): aturan, kualitas kode, visual/UX re-run, bukti submit — semua LOLOS.
- 3 kelemahan diperbaiki: (W1) V1 tanpa wit jam → juara W1; (W2) V3 pasif → gugur turnamen; (W3) check_entry raksasa → dipecah 4 helper (edit ke-2), output byte-identik.
- Strength test 10x: exit 0, stdout 0 byte, stderr 0 byte, semua 57 byte, sha256 sama dengan baseline; run cwd /tmp + default /output lolos.
- main.py final dari 2 pesan tulis/edit — thinking_revised (≥2) aman.
- 3 badge README terverifikasi HTTP 200 SVG.

## Repo (diisi setelah push)
- Repo: https://github.com/Muspinku/makefun-hotfix
- Commit entri: a6d02125c37db13125bd7c9a03fe8cdb61d2196d
- Submitted HEAD: (diisi parent saat bundle/check/submit)

## Yang parent lakukan — bundle → check → submit (deadline final 10 Des 07:01 WIB; ronde 1 tutup 9 Des 15:01 WIB)
- Kit dir: ~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1-kit/
- CLI: <kit dir>/cli/makefun.mjs
- Keypair BENAR: ~/workspace/goals/makefun-token-radar/wallet/solana-keypair.json (JANGAN ~/.makefun/keypairs/makefun.json)
- Sesi builder: /home/hatch/agents/agent-4b36ac11-7ec7-455d-b81b-2ad8afbffbc8/sessions/4b36ac11-7ec7-455d-b81b-2ad8afbffbc8.jsonl (agent id 4b36ac11-7ec7-455d-b81b-2ad8afbffbc8)
- Sesi parent: /home/hatch/agents/agent-47354058-e2e1-42cf-a43b-120bccc04ffa/sessions/47354058-e2e1-42cf-a43b-120bccc04ffa.jsonl (agent id 47354058-e2e1-42cf-a43b-120bccc04ffa)
- Prompt file: parent BUAT dari kata-kata wowo yang membuka run ini (pesan wowo sebelum spawn call) + --prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat" + --notes konteks rantai.
- Perintah:
  1. bundle --dry-run --no-discover --session <sesi builder> --parent-session <sesi parent> --no-family --repo <build dir> --out <bundles/hotfix.tar.gz> --muse-usage <file> --mcp none --harness muse-app --harness-version unrecorded --provider meta --model muse-spark-1.3 --effort default --prompt-file <file prompt kata-kata wowo> --prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat" --notes "rantai: wowo -> main agent -> builder subagent"
  2. bundle (tanpa --dry-run) dengan argumen sama
  3. check --kit <kit> --repo <build dir> --commit <submitted HEAD> --transcripts <bundles/hotfix.tar.gz>
  4. submit --competition u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1 --repo-url https://github.com/Muspinku/makefun-hotfix --commit <submitted HEAD> --bundle <bundles/hotfix.tar.gz> --keypair <keypair benar>
  5. verifikasi status --submission <id> (sukses = stage checked/scored, outcome null)
  6. simpan submission.txt (600 perms) di builds/hotfix/ + update arena-still-alive.md
