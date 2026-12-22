# Catatan Pertemuan 13

1. Ke mana senarai_ganda.py saat pindah ke main di Langkah 3, dan mengapa berkas itu ada di main setelah Langkah 4?
   Saat pindah ke main di Langkah 3, senarai_ganda.py tetap berada di riwayat cabang ganda dan tidak tampak di direktori kerja main karena cabang main belum memuat commit tersebut. Setelah Langkah 4 menjalankan merge --no-ff ganda ke main, perubahan dari cabang ganda digabungkan ke riwayat main sehingga berkas senarai_ganda.py ikut hadir.

2. Operasi apa yang lebih murah pada doubly linked list, dan apa harganya? Jawab dari pengalaman menulis senarai_ganda.py.
   Penyisipan di akhir (sisip_akhir) dan penelusuran mundur menjadi lebih efisien karena ada penunjuk ekor serta tautan sebelum pada tiap simpul. Harganya adalah kebutuhan memori tambahan untuk menyimpan referensi sebelum serta ketelitian ekstra memperbarui kepala, ekor, dan sebelum agar tidak putus.

3. Apa gunanya satu operasi satu commit bila nanti ada metode yang salah?
   Memisahkan setiap operasi ke commit sendiri membuat pelacakan bug jauh lebih cepat karena perubahan per commit kecil dan terfokus. Jika ada metode yang keliru, kita bisa langsung memeriksa diff operasi tersebut atau memperbaikinya lewat commit baru tanpa mengacaukan bagian lain.
