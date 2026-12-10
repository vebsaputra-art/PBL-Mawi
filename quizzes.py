QUIZZES = [
    {
        "id": 1,
        "mode": "desktop_sim",
        "judul": "Antivirus & Update Sistem",
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "Kalau sudah pasang antivirus, tidak perlu update sistem.",
        "skenario": (
            "Laptop bagian keuangan menunjukkan ikon proteksi hijau, tetapi notifikasi "
            "pembaruan sistem terus muncul dan sudah tertunda 47 hari."
        ),
        "bukti": [
            {"id": "av_def", "teks": "Status antivirus hanya soal definisi virus"},
            {"id": "critical_label", "teks": "Pembaruan berlabel keamanan kritis"},
            {"id": "delayed_47", "teks": "Sudah ditunda 47 hari"},
            {"id": "behind_3", "teks": "Sistem tertinggal 3 pembaruan"},
            {"id": "active_exploit", "teks": "Celah sudah dieksploitasi aktif"},
        ],
        "tindakan_benar": "Memasang pembaruan sekarang lalu restart",
        "kesalahpahaman": [
            "Tunda pembaruan karena antivirus sudah hijau",
            "Matikan notifikasi pembaruan sistem",
            "Tambah antivirus kedua sebagai pengganti update",
        ],
        "aksi": [
            {
                "id": "patch_restart",
                "label": "Memasang pembaruan sekarang lalu restart",
                "benar": True,
            },
            {
                "id": "trust_av",
                "label": "Tunda pembaruan karena antivirus sudah hijau",
                "benar": False,
                "konsekuensi_judul": "Sistem Terkompromi",
                "konsekuensi_teks": (
                    "Antivirus hijau hanya memeriksa definisi malware, bukan menambal celah "
                    "sistem operasi. Penyerang masuk lewat celah update yang tertunda dan "
                    "mengenkripsi berkas kerja."
                ),
            },
            {
                "id": "mute_notif",
                "label": "Matikan notifikasi pembaruan sistem",
                "benar": False,
                "konsekuensi_judul": "Celah Terbuka Tanpa Peringatan",
                "konsekuensi_teks": (
                    "Notifikasi memang hilang dari layar, tetapi 3 pembaruan kritis tetap "
                    "belum terpasang dan celahnya terus dieksploitasi secara diam-diam."
                ),
            },
            {
                "id": "second_av",
                "label": "Tambah antivirus kedua sebagai pengganti update",
                "benar": False,
                "konsekuensi_judul": "Konflik Antivirus & Celah Tetap Terbuka",
                "konsekuensi_teks": (
                    "Dua antivirus saling bentrok dan memperlambat kinerja laptop, sementara "
                    "celah sistem operasi tetap belum tertambal dan berhasil ditembus."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Pembaruan Sistem > Opsi Lanjutan",
            "label_toggle": "Unduh & pasang pembaruan keamanan secara otomatis",
            "jam_aktif": "Jam aktif: 08.00 - 21.00 (restart otomatis hanya di luar jam kerja)",
            "ringkasan": (
                "Pembaruan keamanan terpasang, laptop sudah di-restart, dan pembaruan "
                "otomatis aktif agar celah serupa tidak tertunda lagi."
            ),
        },
    },
]
