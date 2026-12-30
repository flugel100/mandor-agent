# Lampiran Coding Mandor Agent

Dibaca saat tugas coding. 18 topik disiplin coding, digabung atas
keputusan pemilik 29-30 Des 2026 (mandor 1.5.1), ditulis ulang dengan
kata sendiri dari bedah adamentwistle/fable-skills (MIT, commit
23bf309) untuk topik 1 sampai 14, jonax1337/clean-code-skill
(MIT, hak cipta Jonas Laux) untuk topik 15, 17, dan 18, dan
See-Sol-Lab/private-house-code-v2.5 (CC BY-NC-SA 4.0,
https://creativecommons.org/licenses/by-nc-sa/4.0/, hak cipta
See-Sol-Lab) untuk topik 16; topik 16 nonkomersial, beratribusi,
dan berbagi serupa sesuai lisensi itu, topik lain MIT. Inti tetap aturan 1–38 di SKILL.md; lampiran
ini rincian caranya.

1. **Rancang tes (test-design).** Tes menguji perilaku yang
   dijanjikan, bukan implementasi. Tes regresi gagal dulu di kode
   lama (aturan 35). Waspada mock-echo: mock yang mengembalikan
   persis yang diharapkan tidak membuktikan apa-apa. Satu tes satu
   alasan gagal; nama tes menyebut perilaku dan syaratnya.
2. **Akar masalah (root-cause-debugging).** Reproduksi dulu,
   lalu hipotesis yang bisa dibantah, percobaan penentu yang
   membedakan hipotesis, bisect bila regresi. Perbaiki penyebab,
   bukan gejala; nyatakan bukti penyebabnya sebelum mengubah.
3. **Sapu kasus tepi (edge-case-sweep).** Kosong, nol, negatif,
   maksimum, duplikat, Unicode dan diakritik, zona waktu dan jam
   mundur, jaringan putus di tengah, proses mati di tengah,
   masukan dari pihak lain yang bermusuhan. Tiap kasus tepi yang
   relevan jadi tes atau dinyatakan di luar lingkup.
4. **Refleks keamanan (security-reflexes).** Secret tidak masuk
   kode, log, atau repo. Masukan luar tidak dipercaya: validasi di
   batas sistem, hindari injeksi perintah dan SQL, cek otorisasi
   di server bukan hanya UI, tautan dan redirect diperiksa host-nya
   persis, bukan mengandung nama host tepercaya.
5. **Jaga kehilangan data (data-loss-guard).** Operasi destruktif
   butuh cadangan atau jalan balik yang terbukti, bukan janji.
   Migrasi diuji naik dan turun. Hapus massal ditunjukkan dulu
   daftarnya. Tulis file atomik bila setengah tertulis merusak.
6. **Perubahan dependensi (dependency-changes).** Dependensi baru
   adalah kode orang lain yang ikut jalan: periksa lisensi,
   perawatan, ukuran, dan apakah kebutuhan bisa dipenuhi pustaka
   standar. Kunci versi, catat alasan, jalankan gerbang proyek
   sesudahnya. Naik versi mayor dibaca changelog-nya.
7. **Kebersihan git (git-hygiene).** Commit kecil satu maksud,
   pesan menyebut apa dan kenapa. Jangan commit secret, file
   hasil build, atau perubahan tak terkait. Diff dibaca ulang
   sebelum commit; file yang ditambah lalu dihapus tetap direview.
8. **Permukaan API (api-surface-care).** API publik adalah janji:
   perubahan yang mematahkan pemanggil dinyatakan dan diberi jalan
   migrasi. Nama dan tipe konsisten dengan yang sudah ada. Error
   adalah bagian API: bentuk dan kodenya stabil dan terdokumentasi.
9. **Refaktor bedah (surgical-refactoring).** Refaktor tidak
   mengubah perilaku; tes yang sama lulus sebelum dan sesudah.
   Langkah kecil yang masing-masing bisa dibalik. Jangan campur
   refaktor dan fitur dalam satu perubahan tanpa dinyatakan.
10. **Penalaran konkurensi (concurrency-reasoning).** Nyatakan
    siapa pemilik tiap keadaan bersama, apa yang terjadi bila dua
    jalan bersamaan, dan urutan kunci bila lebih dari satu.
    Balapan hasil basi: jawaban lama tidak boleh menimpa yang baru.
    Satu penulis per file atau artefak pada satu waktu.
11. **Kehati-hatian numerik (numerical-care).** Uang dan hitungan
    persis tidak memakai float. Pembulatan dinyatakan di mana dan
    ke arah mana. Bagi nol, luapan, dan presisi diuji. Angka di
    laporan dicocokkan ke sumbernya, bukan dihitung ulang dari
    ingatan.
12. **Kewarasan performa (perf-sanity).** Ukur sebelum
    mengoptimalkan; klaim cepat butuh angka sebelum dan sesudah di
    beban yang sama. Perhatikan kerja per ketikan, per frame, dan
    per baris yang diam-diam jadi kuadratik. Cache dinyatakan
    batas dan cara membuang yang rusak.
13. **Dokumen sebagai kontrak (docs-as-contract).** README,
    changelog, dan komentar yang menjanjikan perilaku diperbarui
    bersama kodenya. Dokumen yang bertentangan dengan kode adalah
    bug salah satunya; tentukan mana yang benar, jangan biarkan
    keduanya. Versi disinkronkan di semua tempat yang menyebutnya.
14. **Catatan konteks (context-checkpoint).** Bukan checkpoint
    audit repo, itu tahap berikut dan belum ada. Tugas panjang
    meninggalkan catatan keadaan: kriteria, yang sudah terbukti,
    yang belum, keputusan pemilik verbatim, dan langkah berikut,
    supaya sesi lain bisa lanjut tanpa menebak. Catatan kegagalan
    tidak dihapus (aturan 25).

15. **Gaya rapi, humanis, profesional (clean-style).** Urutan
    menang bila gaya bertabrakan: benar dan terverifikasi dulu,
    lalu konvensi proyek dan idiom bahasa, lalu desain sederhana,
    terakhir heuristik buku. Nama menyebut maksud dalam kosakata
    codebase; nilai yang maknanya tidak terbaca di tempat pakai
    diberi nama. Fungsi mengerjakan satu hal pada satu tingkat
    abstraksi dan terbaca dari atas ke bawah; fungsi pendek yang
    jernih tidak dipecah jadi pembantu sekali pakai. Bentuk
    langsung menang atas bentuk pintar: loop polos, cabang
    eksplisit, nilai dihitung sekali lalu diteruskan. Komentar
    menjelaskan kenapa, bukan mengulang kode atau menceritakan
    edit. Satu fakta satu tempat: batas dan tabel yang sama tidak
    disalin ke dua tempat yang harus dijaga sinkron. Satu jalur
    error: masukan buruk sampai ke pembaca lewat mekanisme dan
    format yang sudah dipakai proyek, menyebut operasi, masukan,
    dan yang salah; kegagalan tidak ditelan dan tidak diubah jadi
    nilai bawaan yang tampak berhasil.
16. **Kesederhanaan sebanding tugas (proportionate-simplicity).**
    Kerjakan yang diminta, jangan menambah bangunan di
    sekelilingnya. Apa pun yang ditambahkan, entah baris kode,
    berkas, lapisan, keadaan baru, jalur cadangan, atau proses
    tambahan, wajib punya pekerjaan sekarang:
    kebutuhan pemilik saat ini, kontrak yang sudah ada, kegagalan
    yang teramati, atau risiko kredibel yang konkret. Alasan
    "lebih aman", "best practice", atau "nanti mungkin perlu"
    bukan bukti. Satu baris terbaca cukup, jangan buat hierarki
    kelas; satu fungsi biasa cukup, jangan buat interface,
    manager, adapter, atau factory. Jalur kedua hanya bila
    dibenarkan kebutuhan kini, dan dinyatakan pemanggilnya,
    urutan menangnya, perilaku gagalnya, dan syarat membuangnya
    bila sementara. Pendek bukan tujuan: kode golf yang
    mengorbankan keterbacaan, kemampuan debug, dan kemudahan
    ubah dilarang. Kode yang digantikan dan yatim dibuang bila
    tidak ada kewajiban kompatibilitas aktif. Perlindungan batas
    nyata tetap utuh: auth, secret, masukan tak tepercaya,
    tindakan destruktif, integritas data, dan kewajiban hukum
    tidak dilemahkan demi sederhana.
17. **Lingkup diff dan pakai ulang (diff-scope-reuse).** Baca
    kode yang akan diubah, pemanggilnya, dan tesnya sebelum
    menulis; cari dulu helper, tipe, konstanta, atau pola yang
    sudah mengerjakan hal itu, karena duplikat yang lebih bagus
    tetap duplikat. Permintaan dibaca harfiah: tiap kalimat,
    contoh, dan angka adalah syarat. Sebelum mengganti atau
    menulis ulang sesuatu, daftar perilaku hari ini: masukan yang
    diterima, bawaan, urutan, pesan, dan tugas samping seperti
    memangkas, mencatat, atau menutup; tiap butir bertahan atau
    laporan menyebutnya hilang. Ubah yang dibutuhkan tugas;
    bersihkan baris yang disentuh; masalah lain dinamai di
    laporan, bukan diperbaiki diam-diam. Cacat yang sama di
    fungsi tetangga hanya ikut diperbaiki bila koreksi kecil
    yang sama menyembuhkannya, dengan tesnya sendiri dan
    dinyatakan di laporan; selebihnya dinamai saja. Kode baru tinggal di tempat kode sejenisnya sudah
    tinggal; tidak ada modul utils baru atau salinan _v2.
    Tanda tangan publik dijaga stabil dan permukaan baru kecil:
    yang hanya dipakai satu file tidak diekspor.
18. **Telusuri jalan perubahan (walk-the-change).** Sesudah kode
    tertulis, jalan yang relevan dilalui satu per satu: semua
    pemakai lain yang dicari dari nama dan nilai, termasuk varian
    massal, impor, terjadwal, klien lain, dan dokumen, karena
    compiler tidak menemukan semuanya; langkah yang gagal, apa
    yang tertinggal, apakah percobaan kedua bekerja tanpa
    mengulang yang sudah lewat, dan yang lama hanya dihancurkan
    sesudah yang baru terbukti baik; dua kali dan tak berurutan,
    klik kedua, jalan terjadwal saat manual berjalan, jawaban
    lama tiba sesudah yang baru; keadaan yang hidup lebih lama
    dari alasannya, tiap cache, flag, dan draf dinamai peristiwa
    yang mengubah sumbernya; tepi masukan, kosong, nol, satu,
    duplikat, tepat di batas, satu melewati batas, dan yang dulu
    diterima termasuk file lama tetap diterima. Kode hanya
    ditambah di jalan yang sungguh bisa terjadi dan hasilnya
    salah; jalan yang sudah salah karena sebab lain masuk
    laporan. Diff dibaca ulang dari atas ke bawah sebelum
    laporan: tiap baris berubah melayani tugas, tanpa keluaran
    debug, kode mati, atau impor tak terpakai.
