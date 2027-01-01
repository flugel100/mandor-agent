# Lampiran Coding Mandor Agent

Dibaca saat tugas coding. 18 topik disiplin coding, digabung atas
keputusan pemilik 29-30 Des 2026 (mandor 1.5.2), ditulis ulang dengan
kata sendiri dari bedah adamentwistle/fable-skills (MIT, commit
23bf309) untuk topik 1 sampai 14, jonax1337/clean-code-skill
(MIT, hak cipta Jonas Laux) untuk topik 15, 17, dan 18, dan
See-Sol-Lab/private-house-code-v2.5 (CC BY-NC-SA 4.0,
https://creativecommons.org/licenses/by-nc-sa/4.0/, hak cipta
See-Sol-Lab) untuk topik 16; topik 16 nonkomersial, beratribusi,
dan berbagi serupa sesuai lisensi itu, topik lain MIT. Inti tetap aturan 1–26 di SKILL.md; lampiran
ini rincian caranya.

1. **Rancang tes (test-design).** Tes menguji perilaku yang
   dijanjikan, bukan implementasi. Tes regresi gagal dulu di kode
   lama dan wajib mengikat jalur produksi (aturan 18). Waspada
   mock-echo: mock yang mengembalikan persis yang diharapkan tidak
   membuktikan apa-apa. Satu tes satu alasan gagal; nama tes
   menyebut perilaku dan syaratnya.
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
14. **Catatan konteks (context-checkpoint).** Tugas panjang
    meninggalkan catatan keadaan: kriteria, yang sudah terbukti,
    yang belum, keputusan pemilik verbatim, dan langkah berikut,
    supaya sesi lain bisa lanjut tanpa menebak. Catatan kegagalan
    tidak dihapus (aturan 25).
15. **Gaya rapi, humanis, profesional (clean-style).** Urutan
    menang bila gaya bertabrakan: benar dan terverifikasi dulu,
    lalu konvensi proyek dan idiom bahasa, lalu desain sederhana,
    terakhir heuristik buku. Nama menyebut maksud dalam kosakata
    codebase; nilai tak jelas diberi nama. Fungsi mengerjakan satu
    hal pada satu tingkat abstraksi; fungsi pendek yang jernih
    tidak dipecah jadi pembantu sekali pakai. Bentuk langsung
    menang atas bentuk pintar. Komentar menjelaskan kenapa, bukan
    mengulang kode. Satu fakta satu tempat. Satu jalur error yang
    menyebut operasi, masukan, dan yang salah; kegagalan tidak
    ditelan atau diubah jadi nilai bawaan yang tampak berhasil.
16. **Kesederhanaan sebanding tugas (proportionate-simplicity).**
    Kerjakan yang diminta, jangan menambah bangunan di
    sekelilingnya. Apa pun yang ditambah (kode, berkas, lapisan,
    jalur cadangan) wajib punya pekerjaan sekarang: kebutuhan
    pemilik, kontrak aktif, kegagalan teramati, atau risiko
    konkret — bukan alasan "nanti mungkin perlu". Satu fungsi
    biasa cukup, jangan buat interface/manager/adapter/factory tak
    perlu. Jalur kedua wajib menyebut pemanggil, urutan menang,
    perilaku gagal, dan syarat membuangnya bila sementara. Kode
    golf yang mengorbankan keterbacaan dilarang. Buang kode yatim;
    tetap jaga batas nyata (auth, secret, masukan tak tepercaya,
    tindakan destruktif, integritas data, kewajiban hukum).
17. **Lingkup diff dan pakai ulang (diff-scope-reuse).** Baca kode
    target, pemanggilnya, dan tesnya sebelum menulis; pakai ulang
    helper/tipe/pola yang sudah ada. Permintaan dibaca harfiah: tiap kalimat, contoh, dan angka adalah syarat.
    Sebelum menulis ulang, daftar perilaku saat ini agar tak ada
    yang hilang diam-diam. Ubah yang dibutuhkan tugas saja; masalah
    lain dinamai di laporan, bukan diperbaiki diam-diam. Cacat
    serupa di fungsi tetangga hanya ikut diperbaiki bila koreksi
    kecil yang sama menyembuhkannya, dengan tes sendiri dan
    dicatat. Taruh kode baru di tempat sejenisnya; jangan buat
    modul `utils` baru atau salinan `_v2`. Jaga tanda tangan
    publik stabil dan permukaan ekspor minimal.
18. **Telusuri jalan perubahan (walk-the-change).** Sesudah kode
    tertulis, telusuri jalur terkait: semua pemanggil (termasuk
    varian massal, impor, terjadwal, klien lain, dan dokumen);
    skenario gagal dan percobaan ulang (yang lama baru dihapus
    sesudah yang baru terbukti baik); eksekusi ganda/tak berurutan;
    masa hidup cache/flag/draf; dan tepi masukan (kosong, nol,
    satu, duplikat, batas, dan format lama). Baca ulang diff dari
    atas ke bawah sebelum melapor: tiap baris melayani tugas, tanpa
    cetak debug, kode mati, atau impor tak terpakai.
