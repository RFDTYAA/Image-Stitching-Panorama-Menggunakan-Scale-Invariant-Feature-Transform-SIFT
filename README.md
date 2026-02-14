## 🖼 Image Stitching / Panorama using SIFT

## Final Project – Mata Kuliah Visi Komputer

Proyek ini merupakan implementasi algoritma **Scale-Invariant Feature Transform (SIFT)** untuk membangun sistem **Image Stitching / Panorama**.

Tujuan proyek ini adalah memahami dan mengimplementasikan konsep:

- Feature Detection
- Feature Description
- Feature Matching
- Homography Estimation
- Image Warping dan Stitching

---

## 📂 Struktur Project

```
UAS_SIFT/
├─ code/
│ ├─ keypoints.py
│ ├─ feature_matching.py
│ ├─ panoramic.py
│ └─ DoG.py
├─ images/
│ ├─ Kolam1.jpg
│ └─ Kolam2.jpg
├─ results/
│ ├─ Keypoints.png
│ ├─ feature_matching.png
│ ├─ panoramic.png
│ └─ DoG.png
├─ requirements.txt
└─ README.md
```

---

## 🧠 Konsep Teori yang Digunakan

### 1️⃣ Scale-Invariant Feature Transform (SIFT)

SIFT adalah algoritma untuk mendeteksi dan mendeskripsikan fitur lokal pada citra.  
Algoritma ini bersifat invariant terhadap:

- Perubahan skala
- Rotasi
- Perubahan pencahayaan ringan

SIFT menghasilkan:

- Keypoints
- Descriptor berdimensi 128

---

### 2️⃣ Lowe Ratio Test

Digunakan untuk mengurangi false matches pada proses feature matching.  
Match diterima jika:

distance(m1) < ratio × distance(m2)

---

### 3️⃣ Homography dan RANSAC

Homography digunakan untuk menghitung transformasi perspektif antar dua citra.

RANSAC digunakan untuk:

- Menghilangkan outlier
- Mendapatkan transformasi yang lebih stabil

---

## 🔬 Metodologi Sistem

Tahapan sistem panorama:

1. Memuat dua citra dengan area overlap
2. Konversi citra ke grayscale
3. Deteksi keypoints dan descriptor menggunakan SIFT
4. Feature matching menggunakan BFMatcher (Euclidean distance)
5. Penyaringan match menggunakan Lowe Ratio Test
6. Estimasi homography menggunakan RANSAC
7. Warping citra
8. Penggabungan citra menjadi panorama
9. Cropping area hitam hasil transformasi

---

## 📦 Library yang Digunakan

- Python 3.x
- OpenCV (opencv-contrib-python)
- NumPy
- Matplotlib

---

## 🖼 Dataset

Dataset yang digunakan merupakan citra pribadi yang diambil menggunakan kamera smartphone dengan overlap antar gambar.

File yang digunakan:

- Kolam1.jpg
- Kolam2.jpg

---

## 📊 Output yang Dihasilkan

Program menghasilkan:

- Visualisasi keypoints pada masing-masing citra
- Visualisasi hasil feature matching
- Hasil citra panorama akhir

Visualisasi ditampilkan menggunakan Matplotlib.

---

## ✍️ Author

Dibuat oleh **Muhammad Rafi Aditya**. </br>
Merupakan sebuah projek Mata Kuliah Visi Komputer </br>
di Universitas Darussalam Gontor, Program Studi Teknik Informatika, Semester 6
