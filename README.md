# Reading Timer (Deteksi Fokus)

## Latar Belakang

Proyek ini dibuat dari permasalahan sederhana:
sering kali saya terdistraksi oleh hal-hal kecil saat belajar, tetapi timer pada stopwatch tetap berjalan.

Akibatnya, banyak waktu terbuang tanpa disadari.

Karena itu, saya membuat sebuah solusi yang dapat **mendeteksi fokus secara otomatis menggunakan kamera** dan menghentikan timer saat saya tidak fokus.

---

## Tujuan

Membuat timer membaca pintar yang dapat:

* Menghitung waktu fokus yang sebenarnya
* Berhenti secara otomatis saat pengguna tidak melihat layar
* Membantu mengurangi waktu terbuang selama sesi belajar

---

## Cara Kerja

Aplikasi ini menggunakan kamera dan deteksi wajah (OpenCV) untuk memantau keberadaan pengguna.

* Jika wajah terdeteksi → timer berjalan (pengguna fokus)
* Jika wajah tidak terdeteksi → timer berhenti (pengguna terdistraksi)

Dengan begitu, timer hanya menghitung **waktu fokus yang nyata**, bukan sekadar waktu yang berlalu.

---

## Fitur

* 🎥 Deteksi wajah secara real-time menggunakan OpenCV
  <img width="1380" height="713" alt="image" src="https://github.com/user-attachments/assets/cd8bcc82-4912-4ea8-a692-55856cc44793" />

* ⏸️ Pause otomatis saat pengguna terdistraksi/menghilang dan Melanjutkan otomatis saat fokus kembali
  <img width="1374" height="725" alt="image" src="https://github.com/user-attachments/assets/9ee4bc3e-0c3c-43d0-a578-a78c57d8afc0" />

* ⏱️ Pilihan timer (1, 3, 5, 10 menit dan costum)
  <img width="713" height="667" alt="image" src="https://github.com/user-attachments/assets/f1f4f24c-f645-4575-b332-72fbb8776a16" />
* 🔔 Notifikasi suara saat waktu habis
  <img width="740" height="691" alt="image" src="https://github.com/user-attachments/assets/3f909788-3131-4d67-86df-a2d2914429f9" />


---

##  Cara Menjalankan

### 1. Install dependensi

```bash
pip install opencv-python customtkinter
```

### 2. Jalankan program

```bash
python kamera.py                                                                     
```

---

## Teknologi yang Digunakan

* Python
* OpenCV
* CustomTkinter
* Threading

---

## Ide di Balik Proyek

Alih-alih hanya mengukur waktu, proyek ini berfokus pada **mengukur perhatian yang sebenarnya**.

Karena terkadang…
kita terlihat sedang belajar, tetapi sebenarnya tidak benar-benar fokus.

---

##  Pengembangan Ke Depan

Proyek ini masih dapat dikembangkan lebih lanjut menjadi sistem pemantauan fokus yang lebih cerdas, seperti:

*  **Deteksi tingkat fokus yang lebih akurat**
  Tidak hanya berdasarkan ada/tidaknya wajah, tetapi juga:

  * Arah pandangan mata (eye tracking)
  * Ekspresi wajah (mengantuk, lelah, dll)

*  **Analisis data fokus pengguna**
  Menyimpan riwayat sesi belajar untuk:

  * Menampilkan statistik fokus harian/mingguan
  * Memberikan insight pola belajar pengguna

*  **Integrasi AI untuk rekomendasi belajar**
  Sistem dapat memberikan saran seperti:

  * Waktu istirahat terbaik
  * Durasi belajar optimal berdasarkan kebiasaan

*  **Pengembangan ke aplikasi mobile**
  Agar dapat digunakan lebih fleksibel di smartphone

*  **Sinkronisasi cloud**
  Menyimpan data fokus secara online agar bisa diakses dari berbagai perangkat

*  **Deteksi distraksi berbasis suara**
  Mendeteksi kebisingan atau aktivitas lain yang mengganggu fokus

*  **Mode produktivitas (Focus Lock)**
  Mengunci aplikasi tertentu saat sesi belajar berlangsung

---

## Catatan

* Pastikan kamera berfungsi dengan baik
* Tekan `ESC` untuk keluar dari jendela kamera

---

## Pembuat

Dibuat dari ide sederhana untuk meningkatkan fokus dan mengurangi distraksi.
