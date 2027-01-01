# Changelog

## 1.5.2 — 2027-01-01

- Consolidated `SKILL.md` from 38 rules (~22.4 KB) to 26 sharper
  rules without dropping any core principle or rule intent.
  Mapping of every 1.5.1 rule to its 1.5.2 home:
  1→1, 2→3, 3→3, 4→4, 5→5, 6→7, 7→8, 8→9, 9→10, 10→10, 11→4,
  12→11, 13→12, 14→15, 15→15, 16→14, 17→16, 18→13, 19→12, 20→14,
  21→21, 22→22, 23→23, 24→24, 25→25, 26→26, 27→16, 28→14, 29→6,
  30→25, 31→23, 32→4, 33→17, 34→15, 35→18, 36→20, 37→19, 38→19.
  New rule 2 handles contradictory owner requests.
- Sharpened criteria-before-work: numbered, objectively checkable
  criteria written before any work; contradictions detected at that
  step; 1:1 match against session evidence at the end.
- Added stdlib `scripts/kunci-kriteria.py` to seal numbered criteria
  with SHA-256 before work, record artefact hashes after work,
  verify afterwards, and log amendments with a reason. Heavy tier
  must use it; reports show the hash. Tests live in
  `scripts/tes-kunci-kriteria.py`.
- Added explicit rule 2: detect conflict while writing criteria,
  never silently resolve, keep literal text with a recorded
  amendment when cheap/reversible, ask when costly/irreversible,
  report the conflict first under bad news.
- Added a fallback ladder for the blind checker (rule 15) when a
  fresh subagent is unavailable, with a required technical reason.
- Tightened tier thresholds (rule 17): the light patch-bump
  exemption applies only to the skill version number itself, not
  dependency or lockfile changes; lint/typecheck configuration is
  its own heavy trigger; Makefile and CI action definitions stay
  sensitive; per-file and per-goal 200-line / 20k-char caps remain.
- Regression tests must fail when production code is reverted, not
  only when a standalone helper is reverted (rule 18).
- Frontmatter is now validated with PyYAML; broken YAML and
  unquoted-colon descriptions are rejected.
- Compact report template now includes the criteria hash and
  amendment log.
- Synced `references/lampiran-coding.md`, `AGENTS.md`, `README.md`,
  CI, and the structure gate to version 1.5.2 and 26 rules.
- Blind-checker first round found hash-script holes (subset
  `cek`, amend artefact wipe) and dropped safeguards (cross-session
  accumulation, checker re-run, task-file verbatim asks, literal
  sentence/example/number). Those were confirmed and fixed.
- Second checker round restored ask-accumulation inheritance,
  mandatory session checks when tooling exists, binding-hash
  wording after amendment, gate locks for restored phrases, and
  refusal to drop numbered criteria without `--longgar`.
- Planted-defect bench and active-repo audit checkpoint remain
  unfinished; the hash gate script is now present.

## 1.5.1 — 2026-12-30

- Gate fixes, nothing loosened. `.env`, `.env.*`, and `.envrc` are now
  rejected; prefixed (`DB_PASSWORD`, `GITHUB_TOKEN`) and quoted JSON
  secrets and all `gh?_` tokens are detected; the secret scan now
  covers the gate script itself; emptied rules or topics can no longer
  be padded by the following heading or paragraph; any CI `write`
  permission fails.
- Added `scripts/tes-cek-struktur.py` (failed on the 1.5.0 gate,
  passes now) and run it in CI; the gate now requires that CI step.
- Combined hardening from two independent patch proposals (Claude and
  GPT): strict UTF-8 decoding fails closed instead of silently
  dropping bytes, symlinks escaping the repository are rejected,
  `actions/checkout` is pinned to a full commit SHA, and bare or
  camelCase `TOKEN=` / `SECRET=` / `myPassword=` assignments are
  detected.
- Fixed the broken two-line heading in `SKILL.md`. No rule text changed.

## 1.5.0 — 2026-12-30

- Public release. The repository is now public so other agent
  owners can use and adapt the skill.
- Sanitised for publication: internal analysis and audit reports
  were removed from the repository and kept in the maintainer's
  private archive; personal references in `SKILL.md`, the coding
  appendix, and this changelog were generalised to "owner".
  No credentials were ever present; the gate secret scan is clean.
- `README.md` rewritten English-first (why, the 38 rules at a
  glance, how to use, layout, honest limits) with an Indonesian
  summary. `AGENTS.md` rewritten in English.
- Added `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`,
  issue templates, and a pull request template.
- Gate script rewritten as a contributor-friendly validator:
  frontmatter, version synchronisation, 38 rules and 18 topics in
  order, required files, CI permissions, licence notices, and a
  secret/personal-identifier scan of every file. The previous
  hash-of-everything gate remains in the private archive history.
- Licence stated honestly: MIT for the maintainer's material,
  CC BY-NC-SA 4.0 for appendix topic 16. Not pure MIT.
- Total remains 38 rules. Version synchronised in `SKILL.md`,
  `README.md`, and `AGENTS.md`.

## 1.4.0 — 2026-12-30

- Lampiran coding naik 14 menjadi 18 topik atas keputusan pemilik:
  gaya rapi humanis profesional, kesederhanaan sebanding tugas,
  lingkup diff dan pakai ulang, telusuri jalan perubahan.
  Ditulis ulang dengan kata sendiri dari bedah
  jonax1337/clean-code-skill (MIT, Jonas Laux) dan
  See-Sol-Lab/private-house-code-v2.5 (CC BY-NC-SA 4.0;
  nonkomersial, beratribusi, berbagi serupa untuk bagian itu).
- Total tetap 38 aturan. Versi disinkronkan di SKILL.md, README,
  AGENTS.md, dan lampiran; gerbang struktur diperbarui ke 18
  topik dan hash kanonik baru.

## 1.3.0 — 2026-12-30

- Putaran 11 audit atas pilihan A pemilik (belum lulus gerbang
  sebelum verifikasi buta putaran ini): inventaris menolak
  symlink berkas/direktori, laporan audit ter-hash dan
  terpindai kalimat penimpa, kuantifier pola secret berbatas
  anti-kuadratik, mode riwayat git wajib 100644, batas total
  objek/byte riwayat, jalur skill aktif dicetak gerbang.

- Audit mandor dengan mandor: kritikus buta putaran 1 GAGAL
  12 major TEXT, bantah pemeriksa kedua 12 terkonfirmasi
  0 terbantah, semua diperbaiki. Laporan di
  `audit-1.2.0/LAPORAN-AUDIT.md`.
- Hierarki eksplisit: keselamatan, hukum, aturan sistem di atas
  perintah pemilik dan skill. Kriteria ber-hash dan amendemen
  tercatat. Ambang dihitung akumulasi per tujuan, dokumen
  instruksi dan dampak besar satu file masuk berat. Pemeriksa
  dapat manifest hash dan akses repo penuh. Bantah diperluas:
  nol temuan berat diaudit, sengketa bukan diputus mandor,
  critical dibekukan buktinya, ASSUMED keamanan/data/ask
  menghalangi gerbang. Pekerjaan berat luar coding memakai
  gerbang severity yang sama.
- Versi di frontmatter SKILL.md sebagai sumber tunggal,
  disinkronkan README, badge, AGENTS.md, lampiran, CHANGELOG.
  CI memeriksa struktur lewat `scripts/cek-struktur.py`.
- Putaran 2-5 audit: gerbang struktur diperkeras (judul dan isi
  kunci tiap aturan/topik, anti-negasi frasa invarian, total aturan,
  rujukan rentang, versi semua dokumen aktif, CI/LICENSE/.gitignore/
  badge wajib, permissions CI contents: read), pindai rahasia
  diperluas (Authorization, kredensial URL, nama variabel berakhiran
  secret/token/password, credentials/keystore/.envrc, UTF-16,
  symlink diikuti). Amendemen putaran 4 dan 5 atas pilihan A pemilik
  dicatat di laporan audit sebelum push.
- Putaran 6 audit atas pilihan A pemilik (belum lulus gerbang, belum push): pindai rahasia menangkap
  Authorization bertitik dua dan bentuk secret lain, arsip zip/tar
  didekompresi, nomor aturan/topik dicek urut, CI anti-netralisasi,
  anti-negasi kalimat dan bagian Larangan/Penerapan wajib utuh,
  ragu klasifikasi wajib berat, penutup ASSUMED wajib dinamai.
- Putaran 7 audit atas pilihan A pemilik (belum lulus gerbang
  sebelum putaran ini): CI dikunci persis (branches, runs-on,
  checkout tanpa ref lama, workflow lain dilarang), frasa
  invarian terikat aturan pemiliknya dan kalimat penimpa
  dilarang, pindai rahasia mencakup gzip/zlib/bz2/lzma,
  variabel kunci generik, dan riwayat git, ragu klasifikasi
  luar coding wajib berat, batas integritas CI dinyatakan.
- Putaran 8 audit atas pilihan A pemilik (belum lulus gerbang):
  ci.yml wajib persis kanonik, frontmatter tepat tiga kunci
  dengan description kanonik, hash isi badan tiap aturan dan
  topik mengunci pemangkasan dan pengecualian bersinonim di
  dalam badan itu saja, pindai rahasia mencakup arsip sampai
  lapis 8, pesan commit dan tag, nama file dan entri arsip,
  serta variabel camelCase. Celah di luar cakupan itu ditemukan
  pemeriksa putaran 8 dan dicatat di laporan audit.
  Branch protection terbukti tidak
  tersedia untuk repo privat gratis (API 403, butuh Pro atau
  publik), repo tetap privat, batas itu dinyatakan di README.
- Putaran 9 audit atas pilihan A pemilik: daftar judul dokumen
  aktif persis dan hash dokumen utuh mengunci bagian di luar
  badan aturan, pindai rahasia mencakup bentuk pwd generik,
  Bearer telanjang, hf_/gsk_, mysql opsi-p, base64 berpadding,
  arsip sampai 32 lapis dengan arsip rusak gagal keras, teks
  PNG, dan riwayat git setara pohon kerja; pemicu berat
  aturan 33 mencakup pelemahan tes, konfigurasi typecheck/lint,
  .gitignore, dan feature flag.
- Putaran 10 audit atas pilihan A pemilik: inventaris berkas repo
  persis sehingga berkas instruksi baru gagal, hash dokumen
  utuh diperluas ke ANALISIS, .gitignore, LICENSE, CHANGELOG,
  dan KRITERIA audit, baca berkas dan kembang arsip berbatas
  ukuran dan jenis berkas, gerbang memeriksa sinkron skill
  aktif bila jalurnya ada, aturan 38 menyatakan perpanjangan
  cap oleh pemilik dan hitungan verifikasi critical.
- Total tetap 38 aturan.

## 1.2.0 — 2026-12-29

- Enam aturan coding baru, aturan 33 sampai 38, dari analisis
  banding coding dan sepuluh keputusan pemilik: ambang verifikasi
  bertingkat (berat wajib 3+ file atau file sensitif), pemeriksa
  buta subagent Muse segar, tes regresi wajib gagal dulu, kunci
  kata asli pemilik dan daftar ask untuk tugas besar, format
  temuan baku dan putaran bantah, cap kritikus 3 putaran.
- Lampiran coding `references/lampiran-coding.md`: 14 topik
  disiplin coding ditulis ulang dari fable-skills (MIT).
- Tahap berikut yang sudah diputuskan: ledger ramping plus skrip
  gerbang, bench cacat tanam saat perubahan besar, checkpoint
  audit repo aktif pemilik.
- Total aturan menjadi 38. Versi disinkronkan di README, SKILL.md,
  dan AGENTS.md.

## 1.1.0 — 2026-12-27

- Enam aturan koreksi diri baru, aturan 27 sampai 32, atas perintah
  pemilik: jangan klaim selesai terlalu cepat, pemeriksaan visual
  wajib, cek semua sesi sebelum lapor status, laporkan kemajuan
  tanpa ditanya, skor hasil sendiri diturunkan dulu, kerjakan
  jangan bertanya yang sederhana.
- Total aturan menjadi 32. Versi disinkronkan di README dan
  deskripsi repo.

## 1.0.0 — 2026-12-27

- Rilis pertama: skill mandor-agent, skill utama yang selalu aktif
  di semua sesi atas keputusan pemilik.
- 26 aturan bernomor dalam kelompok Sebelum kerja, Saat kerja,
  Verifikasi, dan Laporan, plus kelompok pendukung Kedudukan,
  Prinsip inti, Penerapan per jenis pekerjaan, Larangan, Sumber.
- Disiplin kerja digabung dari bedah repo adamentwistle/fable-skills
  (39 skill, MIT, commit 23bf309), ditulis ulang dengan kata
  sendiri; klaim benchmark sumber dicatat dengan caveat-nya.
- README profil standar, AGENTS.md, lisensi MIT, CI validasi
  struktur SKILL.md.
