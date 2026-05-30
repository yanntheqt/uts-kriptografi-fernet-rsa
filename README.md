# 🔐 UTS Kriptografi

## Implementasi dan Perbandingan Kriptografi Simetris (Fernet) dan Kriptografi Asimetris (RSA) Menggunakan Python

Program ini merupakan implementasi dan analisis perbandingan dua metode kriptografi yang banyak digunakan dalam keamanan informasi, yaitu **Fernet** sebagai kriptografi simetris dan **RSA** sebagai kriptografi asimetris. Program dikembangkan menggunakan bahasa pemrograman Python untuk membandingkan karakteristik kedua algoritma berdasarkan kecepatan proses enkripsi, ukuran ciphertext, dan tingkat keamanan dasar.

---

## 👨‍🎓 Identitas Mahasiswa

| Keterangan  | Data                              |
| ----------- | --------------------------------- |
| Nama        | Adrian Susanto                    |
| NIM         | 10584111XXXX                      |
| Kelas       | 4G Informatika                    |
| Mata Kuliah | Kriptografi                       |
| Universitas | Universitas Muhammadiyah Makassar |

---

## 📖 Deskripsi Program

Kriptografi merupakan teknik yang digunakan untuk menjaga keamanan informasi dengan cara mengubah data asli (*plaintext*) menjadi data yang tidak dapat dipahami (*ciphertext*).

Pada proyek ini digunakan dua pendekatan kriptografi:

### 🔹 Fernet (Kriptografi Simetris)

Fernet menggunakan satu kunci yang sama untuk proses enkripsi dan dekripsi. Metode ini dikenal memiliki kecepatan yang tinggi dan cocok digunakan untuk mengenkripsi data dalam jumlah besar.

### 🔹 RSA (Kriptografi Asimetris)

RSA menggunakan pasangan kunci publik (*public key*) dan kunci privat (*private key*). Metode ini menawarkan tingkat keamanan yang lebih tinggi untuk proses pertukaran data dan autentikasi digital.

---

## 🎯 Tujuan Program

Program dibuat untuk:

* Mengimplementasikan algoritma Fernet dan RSA.
* Membandingkan karakteristik kriptografi simetris dan asimetris.
* Mengukur kecepatan proses enkripsi.
* Membandingkan ukuran ciphertext yang dihasilkan.
* Menganalisis tingkat keamanan dasar masing-masing algoritma.

---

## ⚙️ Teknologi yang Digunakan

* Python 3.x
* Cryptography Library
* Fernet Encryption
* RSA 2048-bit
* SHA-256
* OAEP Padding

---

## 📂 Struktur Project

```text
.
├── symmetric_vs_asymmetric.py
├── README.md
└── requirements.txt
```

---

## ✨ Fitur Program

✅ Implementasi Fernet (Simetris)

✅ Implementasi RSA (Asimetris)

✅ Pengujian Kecepatan Enkripsi

✅ Pengujian Ukuran Ciphertext

✅ Analisis Tingkat Keamanan Dasar

✅ Tabel Perbandingan Otomatis

---

## 🚀 Cara Menjalankan Program

### 1. Clone Repository

```bash
git clone https://github.com/USERNAME/uts-kriptografi-fernet-rsa.git
cd uts-kriptografi-fernet-rsa
```

### 2. Install Library

```bash
pip install cryptography
```

atau

```bash
pip install -r requirements.txt
```

### 3. Jalankan Program

```bash
python symmetric_vs_asymmetric.py
```

---

## 📊 Hasil Pengujian

Program akan menampilkan:

* Plaintext
* Ciphertext Fernet
* Ciphertext RSA
* Waktu enkripsi
* Ukuran ciphertext
* Tabel perbandingan

Contoh hasil:

| Aspek             | Fernet      | RSA           |
| ----------------- | ----------- | ------------- |
| Jenis             | Simetris    | Asimetris     |
| Waktu Enkripsi    | Lebih Cepat | Lebih Lambat  |
| Ukuran Ciphertext | Lebih Kecil | Lebih Besar   |
| Keamanan Dasar    | Tinggi      | Sangat Tinggi |

---

## 🔍 Analisis Singkat

Berdasarkan hasil pengujian, Fernet memiliki keunggulan pada kecepatan proses dan efisiensi ukuran ciphertext karena menggunakan satu kunci yang sama untuk proses enkripsi dan dekripsi. Sebaliknya, RSA menggunakan pasangan kunci publik dan privat sehingga memberikan tingkat keamanan yang lebih tinggi dalam pertukaran data dan autentikasi digital.

Pemilihan algoritma bergantung pada kebutuhan sistem. Fernet lebih cocok digunakan untuk enkripsi data dalam jumlah besar, sedangkan RSA lebih sesuai digunakan untuk distribusi kunci dan keamanan komunikasi.

---

## 📝 Kesimpulan

Fernet dan RSA memiliki karakteristik yang berbeda. Fernet unggul dalam performa dan efisiensi, sedangkan RSA unggul dalam aspek keamanan dan pengelolaan kunci. Kedua metode memiliki peran penting dalam sistem keamanan modern dan sering digunakan secara bersamaan untuk memperoleh keamanan dan efisiensi yang optimal.

---

## 📚 Repository

Tugas Ujian Tengah Semester (UTS) Mata Kuliah Kriptografi Tahun 2026.

⭐ Implementasi Perbandingan Kriptografi Simetris (Fernet) dan Asimetris (RSA) Menggunakan Python.
