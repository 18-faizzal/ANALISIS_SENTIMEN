UlasKu — Sistem Analisis Sentimen & Aspek Ulasan Produk Berbasis Machine Learning
UlasKu merupakan aplikasi web berbasis Machine Learning yang digunakan untuk menganalisis ulasan produk berbahasa Indonesia. Sistem menggunakan model RoBERTa untuk mengklasifikasikan sentimen (positive, neutral, negative) beserta skor keyakinannya, serta mendeteksi aspek yang dibahas pada setiap ulasan.
Proyek ini dikembangkan sebagai implementasi konsep Sistem Operasi, khususnya pengelolaan proses, CPU (thread), memori, containerization, dan orchestration menggunakan Docker serta Kubernetes.
1. Fitur Utama
Sentiment Analysis — Mengklasifikasikan ulasan menjadi positive, neutral, atau negative.
Confidence Score — Menampilkan skor keyakinan prediksi dalam persen.
Aspect Detection — Mendeteksi aspek ulasan: Pengiriman, Kualitas Produk, Harga, dan Pelayanan.
Batch Analysis — Menganalisis banyak ulasan sekaligus (satu ulasan per baris).
REST API — Menghubungkan frontend, backend, dan model melalui FastAPI.
Health Check & Readiness — Endpoint `/healthz`, `/ready`, dan `/health` untuk pemantauan layanan.
Prometheus Metrics — Metrik jumlah request, latensi inferensi, dan distribusi label di `/metrics`.
Containerization — Menjalankan aplikasi dalam container menggunakan Docker (user non-root).
Container Orchestration — Mengelola layanan menggunakan Kubernetes.
2. Teknologi yang Digunakan
Komponen	Teknologi
Frontend	Python, Streamlit
Backend	Python, FastAPI
Machine Learning	RoBERTa (Hugging Face Transformers), PyTorch
Monitoring Aplikasi	Prometheus Client
Containerization	Docker
Multi-container Management	Docker Compose
Orchestration	Kubernetes
Local Kubernetes	Minikube
Resource Monitoring	Metrics Server
3. Arsitektur Sistem
Aplikasi terdiri dari tiga layanan utama yang dijalankan menggunakan container.
Frontend: Menyediakan antarmuka untuk memasukkan ulasan dan melihat hasil analisis.
Backend: Menerima permintaan dari frontend, memvalidasi input, meneruskan teks ke model, lalu menambahkan hasil deteksi aspek.
Model Service: Memproses teks dan menghasilkan label sentimen beserta skor prediksi.
Layanan	Fungsi	Port
`frontend`	Antarmuka web Streamlit	8501
`backend-api`	Orkestrasi dan deteksi aspek berbasis kata kunci	8000
`model-service`	Inferensi sentimen (RoBERTa, 3 kelas)	8001
Alur sistem:
```
        USER
         |
         v
     FRONTEND
     (Streamlit)
         |
         v
      BACKEND
      (FastAPI)
         |
         v
    MODEL SERVICE
   (RoBERTa + PyTorch)
         |
         v
   PREDICTION RESULT
 (label + score + aspek)
         |
         v
    FRONTEND RESULT
```
Aspek yang dideteksi:
Aspek	Contoh kata kunci
Pengiriman	kirim, kurir, lambat, packing, kemasan
Kualitas Produk	bagus, rusak, awet, ori, cacat
Harga	harga, murah, mahal, diskon, promo
Pelayanan	penjual, seller, respon, ramah, admin
Jika tidak ada kata kunci yang cocok, aspek diberi label `Umum`.
4. Struktur Direktori
Nama folder induk harus `model_ai` agar nama image pada manifest Kubernetes sesuai.
```
model_ai/
│
├── docker-compose.yml
├── k8s-ulasku.yaml
│
├── model/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── __init__.py
│   ├── app.py
│   └── saved_model/
│       ├── config.json
│       ├── model.safetensors
│       ├── tokenizer.json
│       └── tokenizer_config.json
│
└── app/
    ├── backend/
    │   ├── Dockerfile
    │   ├── requirements.txt
    │   └── backend.py
    │
    └── frontend/
        ├── Dockerfile
        ├── requirements.txt
        └── frontend.py
```
5. Persiapan Lingkungan
Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:
Docker Desktop (Docker Engine dan Docker Compose).
Minikube dan kubectl untuk deployment Kubernetes.
RAM yang cukup untuk container (disarankan minimal 4 GB).
Pastikan Docker berjalan dengan baik melalui perintah:
```
docker version
docker compose version
```
Periksa apakah bagian Server pada output `docker version` sudah tersedia.
Pastikan juga file model berikut tersedia di `model/saved_model/`:
```
config.json
model.safetensors
tokenizer.json
tokenizer_config.json
```
6. Tahapan Pengerjaan Proyek
Tahap 1 — Persiapan Proyek
Menyiapkan struktur direktori frontend, backend, model, Docker, dan Kubernetes.
Menyiapkan environment pengembangan.
Memastikan seluruh dependensi tersedia.
Tahap 2 — Pengembangan Machine Learning
Menyiapkan model RoBERTa untuk klasifikasi sentimen 3 kelas.
Menyimpan model dan tokenizer ke direktori `saved_model`.
Menyiapkan layanan model (FastAPI) agar dapat menerima permintaan prediksi.
Menambahkan metrik Prometheus dan endpoint health/readiness.
Tahap 3 — Pengembangan Backend
Membuat REST API menggunakan FastAPI.
Membuat endpoint `/analyze` untuk menerima daftar ulasan.
Menghubungkan backend dengan model-service.
Menambahkan deteksi aspek berbasis kata kunci.
Mengembalikan hasil dalam format JSON.
Tahap 4 — Pengembangan Frontend
Membuat antarmuka menggunakan Streamlit.
Membuat halaman untuk memasukkan ulasan.
Menghubungkan frontend dengan backend melalui API.
Menampilkan sentimen, skor, dan aspek.
Tahap 5 — Containerization dengan Docker
Membuat Dockerfile untuk masing-masing layanan.
Mengatur komunikasi antarlayanan.
Membuat konfigurasi Docker Compose.
Menjalankan seluruh layanan dalam container.
Memastikan aplikasi dapat diakses melalui localhost.
Tahap 6 — Orchestration dengan Kubernetes
Menyiapkan cluster Kubernetes menggunakan Minikube.
Membuat konfigurasi Deployment dan Service untuk setiap layanan.
Menerapkan konfigurasi menggunakan kubectl.
Memastikan seluruh Pod berjalan dalam kondisi Ready.
Mengakses aplikasi melalui Minikube Service atau Port Forwarding.
Tahap 7 — Pengujian dan Monitoring
Menguji endpoint kesehatan dan readiness.
Memantau penggunaan CPU dan memori setiap Pod.
Menguji pengaruh jumlah thread inferensi terhadap latensi.
Menguji scaling replika model-service.
Menguji self-healing dengan menghapus salah satu Pod.
7. Cara Menjalankan Aplikasi Secara Lokal
Jalankan perintah berikut dari root repository (folder yang berisi `docker-compose.yml`).
1. Validasi konfigurasi Docker Compose
```
docker compose config --quiet
```
2. Build dan jalankan aplikasi
```
docker compose up --build
```
Build pertama membutuhkan waktu beberapa menit karena mengunduh PyTorch dan menyalin model (~500 MB). Tunggu hingga log model-service menampilkan `Application startup complete`.
3. Periksa status container
```
docker compose ps
```
4. Akses aplikasi
Buka browser dan kunjungi:
```
http://localhost:8501
```
Masukkan ulasan, satu per baris, misalnya:
```
Barangnya bagus banget, pengiriman cepat!
Kecewa, kemasan rusak dan lambat
Harganya murah tapi penjualnya tidak respon
```
Pengujian API
Periksa endpoint kesehatan dan readiness:
```
curl -fsS http://localhost:8000/health
curl -fsS http://localhost:8001/healthz
curl -fsS http://localhost:8001/ready
```
Uji analisis ulasan (Linux/macOS/Git Bash):
```
curl -fsS http://localhost:8000/analyze \
  -H 'Content-Type: application/json' \
  -d '{"texts":["Barangnya bagus, pengiriman cepat!"]}'
```
Uji analisis ulasan (Windows PowerShell):
```
Invoke-RestMethod -Method Post -Uri http://localhost:8000/analyze `
  -ContentType 'application/json' `
  -Body '{"texts":["Barangnya bagus, pengiriman cepat!"]}'
```
Respons berisi teks ulasan, label sentimen, skor, dan daftar aspek:
```
{
  "results": [
    {
      "text": "Barangnya bagus, pengiriman cepat!",
      "label": "positive",
      "score": 0.98,
      "aspects": ["Pengiriman", "Kualitas Produk"]
    }
  ]
}
```
(Nilai `score` hanya ilustrasi; nilai aktual ditentukan model.)
Dokumentasi API interaktif tersedia di `http://localhost:8000/docs`, dan metrik Prometheus di `http://localhost:8001/metrics`.
Menghentikan Aplikasi
Untuk melihat log container:
```
docker compose logs --tail=100
```
Untuk menghentikan seluruh layanan:
```
docker compose down
```
8. Deployment Menggunakan Kubernetes
8.1 Persiapan Cluster
Pastikan Docker Desktop sudah berjalan.
Jalankan Minikube:
```
minikube start --driver=docker --cpus=2 --memory=3072
```
Aktifkan Metrics Server:
```
minikube addons enable metrics-server
```
8.2 Build Image
Manifest menggunakan `imagePullPolicy: Never`, sehingga image harus tersedia di dalam cluster.
```
docker compose build
```
Muat image ke Minikube:
```
minikube image load model_ai-model-service:latest
minikube image load model_ai-backend-api:latest
minikube image load model_ai-frontend:latest
```
(Pada Docker Desktop Kubernetes, langkah memuat image tidak diperlukan.)
8.3 Deploy Aplikasi
Jalankan perintah:
```
kubectl apply -f k8s-ulasku.yaml
```
Verifikasi deployment:
```
kubectl get pods
kubectl get svc
```
Tunggu hingga seluruh Pod berstatus `Running` dan `1/1 Ready`.
Akses aplikasi:
```
minikube service frontend --url
```
Alternatif menggunakan port forwarding:
```
kubectl port-forward service/frontend 8501:8501
```
Kemudian buka http://127.0.0.1:8501.
9. Monitoring dan Pengujian Sistem Operasi
Pengujian dilakukan untuk mengamati bagaimana sistem mengelola resource ketika aplikasi dijalankan dalam lingkungan container dan Kubernetes.
9.1 CPU Management
Mengamati penggunaan CPU setiap Pod:
```
kubectl top pods
```
Jumlah thread inferensi PyTorch diatur melalui variabel lingkungan `TORCH_NUM_THREADS` (default: 1). Untuk mengubahnya pada model-service:
```
kubectl set env deployment/model-service TORCH_NUM_THREADS=4
```
Bandingkan latensi inferensi (`model_inference_latency_seconds`) pada `/metrics` untuk nilai thread 1, 2, dan 4.
9.2 Memory Management
Mengamati penggunaan memori setiap Pod:
```
kubectl top pods
```
Model RoBERTa dimuat ke memori saat startup, sehingga model-service memiliki penggunaan memori jauh lebih besar dibanding layanan lain. Pengujian dapat dikaitkan dengan memory request, memory limit, serta mekanisme OOM Killer ketika container melewati batas memori.
9.3 Scaling
Menambah jumlah replika model-service secara manual:
```
kubectl scale deployment model-service --replicas=3
kubectl get pods -w
```
Kirim beban (misalnya banyak ulasan sekaligus) ke `/analyze` dan amati distribusi beban serta throughput.
9.4 Horizontal Pod Autoscaler (Opsional)
Manifest bawaan belum memiliki resource request/limit dan HPA. Untuk menguji autoscaling, tambahkan pada container `model-service`:
```
resources:
  requests:
    cpu: "250m"
    memory: "512Mi"
  limits:
    cpu: "500m"
    memory: "1Gi"
```
Lalu buat HPA:
```
kubectl autoscale deployment model-service --cpu-percent=65 --min=1 --max=4
kubectl get hpa model-service --watch
```
9.5 Self-Healing
Hapus salah satu Pod model-service:
```
kubectl get pods
kubectl delete pod <nama-pod-model-service>
kubectl get pods -w
```
Kubernetes diharapkan membuat Pod pengganti hingga kembali Ready.
10. Troubleshooting
Masalah	Penyebab / Solusi
`error during connect`	Docker Desktop belum berjalan
`failed to read dockerfile` / `COPY failed`	Nama file atau struktur folder belum sesuai bagian 4
Frontend: "Gagal terhubung ke backend-api"	Model-service masih memuat model; tunggu lalu coba lagi
Timeout saat mengunduh PyTorch	Ulangi `docker compose up --build`
Pod `ImagePullBackOff` / `ErrImageNeverPull`	Image belum dimuat ke cluster (lihat bagian 8.2)
11. Catatan
Pastikan Docker Desktop berjalan sebelum menjalankan Docker Compose maupun Minikube dengan driver Docker.
Jalankan perintah dari root repository.
Nama folder induk harus `model_ai` agar nama image sesuai dengan manifest Kubernetes.
Tunggu hingga seluruh Pod berstatus Ready sebelum melakukan pengujian.
Deteksi aspek masih berbasis kata kunci sehingga belum memahami konteks (misalnya negasi) dan belum ada sentimen per aspek.
Penggunaan resource dapat berbeda bergantung pada spesifikasi perangkat dan beban aplikasi.
UlasKu — Machine Learning Based Product Review Sentiment & Aspect Analysis System.
