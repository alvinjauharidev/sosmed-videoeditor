# 🎬 sosmed-videoeditor

**AI-Driven Automated Video Editing & Style Extraction Framework**

`sosmed-videoeditor` adalah repositori terstruktur yang berisi kumpulan *master prompt*, templat panduan gaya (*style guidelines*), serta mesin ekstraksi gaya (*style extractor engine*) untuk mengotomatisasi proses *video editing* konten media sosial menggunakan AI Agent maupun *multimodal LLM*.

---

## 📂 Struktur Repositori

```text
sosmed-videoeditor/
├── master-prompt/                         # Prompt utama untuk menginstruksikan AI Video Editing Agent
├── ready_guideline_style/                 # Kumpulan dokumen style guideline siap pakai (pacing, B-roll, zoom, audio, typography)
└── reference-video-style-extractor-engine/ # Engine/prompt untuk mengekstrak parameter teknis dari video referensi ke format guideline
```

---

## ✨ Fitur & Alur Kerja Utama

Repositori ini dirancang dengan pendekatan **2-tahap (Extract & Execute)** agar gaya editing tetap konsisten di berbagai video:

1. **Style Extraction (`reference-video-style-extractor-engine`)**
   * Menganalisis video referensi (baik rekaman *talking-head*, tutorial, maupun *short-form* vertikal).
   * Mengekstrak parameter teknis seperti ritme pemotongan (*cut pacing*), pola *zoom/framing*, tata letak *B-roll*, gaya *subtitle/typography*, *color grading*, hingga standar *audio mixing*.
   * Mengonversi hasil analisis menjadi dokumen panduan terstruktur (`STYLE_GUIDELINE.md`).

2. **Ready-to-Use Guidelines (`ready_guideline_style`)**
   * Menyediakan berbagai preset aturan gaya editing yang sudah dikalibrasi dan siap langsung disuntikkan ke dalam konteks AI Agent tanpa perlu *reverse-engineering* ulang dari nol.

3. **Autonomous Execution (`master-prompt`)**
   * Menyediakan *system/master prompt* terpadu yang menggabungkan logika pemrosesan video mentah (*raw footage*) dengan dokumen *style guideline* pilihan untuk mengeksekusi proses editing secara otomatis (baik melalui antarmuka web multimodal maupun CLI/local agent).

---

## 🚀 Cara Penggunaan

### Tahap 1: Ekstraksi Gaya dari Video Referensi *(Opsional)*
Jika Anda memiliki video referensi dengan gaya editing baru yang ingin ditiru:
1. Buka direktori `reference-video-style-extractor-engine/`.
2. Gunakan *prompt* / skrip yang tersedia bersama video referensi Anda.
3. Simpan output parameter teknis yang dihasilkan ke dalam folder `ready_guideline_style/` sebagai file panduan baru (misalnya `STYLE_GUIDELINE_CUSTOM.md`).

### Tahap 2: Eksekusi Editing Video Mentah
1. Pilih file panduan gaya yang diinginkan dari folder `ready_guideline_style/`.
2. Ambil templat instruksi utama dari folder `master-prompt/`.
3. Masukkan isi *style guideline* pilihan Anda ke dalam *master prompt*, lalu jalankan bersama video mentah (*raw video*) pada AI Agent / alat editing pilihan Anda.

---

## 🛠️ Kustomisasi Parameter Guideline

Saat membuat atau memodifikasi file di dalam `ready_guideline_style/`, pastikan mencakup komponen berikut agar agen dapat mengeksekusinya secara presisi:
* **Pacing & Cuts:** Ambang batas pemotongan jeda hening (*silence threshold*) dan pembersihan *filler words*.
* **Framing & Motion:** Skala *punch-in / zoom* dinamis untuk menutupi *jump cut* dan menjaga retensi visual.
* **B-Roll & Overlay:** Aturan penempatan, durasi tampil, dan transisi visual pendukung.
* **Typography & Captions:** Jenis *font*, ukuran, posisi *safe-zone* media sosial (Reels/TikTok/Shorts), dan *highlight* kata kunci.
* **Audio & Color:** Target *loudness* (misalnya `-14 LUFS`), *audio ducking* untuk musik latar, serta penyesuaian warna dasar.

---

## 🤝 Kontribusi & Lisensi

Repositori ini terbuka untuk pengembangan dan penyesuaian *workflow* AI video editing pribadi maupun tim. Silakan *fork* atau sesuaikan parameter pada masing-masing folder sesuai kebutuhan produksi konten Anda.

