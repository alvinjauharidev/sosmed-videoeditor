# TUGAS: EKSTRAK STYLE GUIDELINE DARI HASIL EDIT FINAL

Analisis seluruh parameter teknis, script pemrosesan, dan pengaturan visual/audio yang telah kamu terapkan pada hasil video final (`output_edited_v1.mp4`), lalu dokumentasikan menjadi satu file panduan gaya lengkap bernama **`STYLE_GUIDELINE.md`**.

## STRUKTUR DOKUMEN `STYLE_GUIDELINE.md` (WAJIB LENGKAP & PRESISI)
Pastikan isi file tersebut memuat angka eksak, rumus kurva, kode warna hex, dan parameter FFmpeg/Python yang digunakan pada versi final ini, dengan susunan sebagai berikut:

1. **Video & Export Specifications:**
   - Resolusi, aspek rasio, FPS, codec video/audio, bitrate, dan target ruang warna.
2. **Pacing & Silence Removal Rules:**
   - Ambang batas desibel (*silence threshold* dalam dB), durasi jeda minimum sebelum dipotong, serta buffer *padding* (ms) di awal/akhir potongan.
3. **Camera Framing & Ultra-Smooth Zoom Specs:**
   - Skala *default* dan skala *punch-in* (misal: `100%` ke `118%`), titik jangkar (*anchor/crop offset*), durasi transisi zoom, serta **rumus kurva interpolasi eksak** (misal: *Cubic Ease-In-Out* / *Sinusoidal*) beserta metode anti-jitter yang digunakan.
4. **Minimalist Split-Demo B-Roll Architecture:**
   - Rasio pembagian layar atas-bawah (koordinat/persentase tinggi panel B-roll vs panel pembicara).
   - Aturan desain visual B-roll: palet warna latar belakang (kode Hex), aturan maksimal elemen (1 fokus utama), *negative space/padding*, gaya garis (*hairline border*), dan animasi masuk/keluar elemen.
5. **Subtitle & Kinetic Typography (Konsisten di Semua Segmen):**
   - Posisi koordinat vertikal (terkunci di area bawah untuk mode *full-screen* maupun *split-screen*), nama font, ukuran huruf (teks reguler vs kata kunci *highlight*), warna teks (Hex), parameter *drop shadow* (warna, *opacity*, *offset*, *blur*), dan spesifikasi animasi kemunculan teks versi final.
6. **Color Grading & Visual Tone:**
   - Nilai eksak filter warna/pencahayaan (`brightness`, `contrast`, `saturation`, `gamma`, atau parameter *color balance*).
7. **Audio Mixing & SFX Rules:**
   - Target normalisasi vokal (LUFS/dB), aturan penempatan SFX, dan rasio *auto-ducking* BGM (jika ada).
8. Hasil skill harus memiliki struktur seperti yang gw upload ini
## OUTPUT YANG DIMINTA
1. Simpan dokumen tersebut ke dalam file **`STYLE_GUIDELINE.md`** dan berikan tautan unduhnya agar bisa saya simpan di komputer.
2. Tampilkan juga ringkasan isi file tersebut langsung di dalam chat ini.

