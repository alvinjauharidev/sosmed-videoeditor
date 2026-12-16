# TUGAS: AUTO-EDIT VIDEO BERDASARKAN STYLE GUIDELINE

Lakukan pengeditan video secara otomatis menggunakan environment Python/FFmpeg berdasarkan file **video mentah** dan dokumen **Style Guideline** yang saya lampirkan/unggah di chat ini.

## 1. FILE INPUT (TERLAMPIR)
- **Video Mentah:** `[Nama_File_Video_Mentah.mp4]`
- **Style Guideline:** `[Nama_File_Style_Guideline.md / .pdf / .txt]`
- **Aset Tambahan (jika diunggah):** `[Nama_File_Font.ttf / SFX.mp3 / BGM.mp3]`

## 2. INSTRUKSI EKSEKUSI (WAJIB PRESISI)
Baca dan ekstrak seluruh aturan teknis dari file **Style Guideline** terlebih dahulu, lalu terapkan secara konsisten ke dalam script pemrosesan video (`ffmpeg`, `moviepy`, `opencv`, atau `whisper`) dengan aturan berikut:

1. **Pemotongan & Pacing (Jump Cuts):**
   - Deteksi dan potong bagian hening (*silence/dead air*) sesuai ambang batas desibel (dB) dan durasi jeda yang tertulis di Style Guideline.
   - Pertahankan ritme perpindahan antar klip agar terasa padat dan dinamis sesuai aturan pacing.

2. **Zoom, Framing & Camera Motion:**
   - **Dynamic Zoom / Punch-in:** Terapkan skala pembesaran (zoom-in/out) pada titik-titik penekanan bicara atau interval waktu yang sama persis dengan pola di Style Guideline.
   - **Smooth Keyframe Interpolation:** Pastikan setiap transisi zoom atau pergeseran framing (*pan/crop*) menggunakan kurva percepatan halus yang sama persis dengan guideline (hindari patahan mendadak atau *jitter* piksel).
   - **Center Framing:** Jaga agar posisi wajah/subjek utama tetap proporsional di tengah layar saat di-zoom.

3. **B-Roll & Split Layout:**
   - Terapkan seluruh aturan desain, tata letak (*split-screen / overlay*), palet warna, tipografi B-roll, jumlah elemen visual, dan animasi masuk/keluar B-roll persis seperti yang didefinisikan dalam Style Guideline.
   - Pastikan B-roll muncul hanya pada segmen penjelasan kunci yang relevan dengan transkrip.

4. **Subtitle & Motion Typography:**
   - Generate transkrip otomatis yang akurat (gunakan Whisper jika tersedia, sesuai bahasa pada video).
   - Render subtitle ke dalam video menggunakan spesifikasi persis dari Style Guideline: jenis font, ukuran, warna teks, *stroke/drop shadow*, posisi vertikal layar (tetap konsisten baik saat *full-screen* maupun saat B-roll muncul), serta kurva animasi kemunculan teks (*kinetic motion*).

5. **Color Grading & Audio Mixing:**
   - Terapkan penyesuaian *brightness, contrast, saturation, gamma,* atau kurva warna via FFmpeg agar pencahayaan menyamai target di Style Guideline.
   - Normalisasikan level audio vokal utama agar jernih dan konsisten. Sisipkan SFX (*whoosh, pop, dll.*) atau BGM dengan *auto-ducking* sesuai aturan guideline.

## 3. TAHAPAN PENGERJAAN & VERIFIKASI
1. **Rencana Kerja:** Tampilkan ringkasan singkat parameter teknis yang kamu baca dari file Style Guideline sebelum mulai merender.
2. **Pemrosesan Video:** Jalankan script pemrosesan secara bertahap dan tangani error library/codec secara mandiri jika terjadi kendala di sandbox.
3. **Quality Control:** Ekstrak 4 gambar *screenshot* (frame) dari hasil editan (saat zoom aktif, saat subtitle muncul, dan saat B-roll aktif) untuk memastikan tata letak rapi dan tidak bertabrakan.
4. **Output Akhir:** Simpan hasil akhir dengan nama **`output_edited_final.mp4`** (resolusi & FPS sesuai guideline, format H.264/AAC) dan berikan tautan unduhnya di akhir respons.

