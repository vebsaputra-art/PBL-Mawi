QUIZZES = [
    {
        "id": 1,
        "judul": "Antivirus & Update Sistem",
        "poin": 150,
        "multi_pilih": True,
        "mitos": "Kalau sudah pasang antivirus, tidak perlu update sistem.",
        "skenario": (
            "Laptop bagian keuangan berstatus antivirus hijau, tetapi notifikasi "
            "pembaruan keamanan kritis sudah tertunda 47 hari dan celahnya sedang "
            "dieksploitasi aktif."
        ),
        "investigasi": [
            {
                "judul": "Cek Status Antivirus",
                "deskripsi": (
                    "Pastikan ikon hijau hanya menandakan definisi virus terkini, "
                    "bukan jaminan OS aman."
                ),
            },
            {
                "judul": "Audit Log Pembaruan",
                "deskripsi": (
                    "Periksa pembaruan OS yang tertunda, durasi penundaan, "
                    "dan status eksploitasi aktif."
                ),
            },
            {
                "judul": "Eksekusi Remediasi",
                "deskripsi": (
                    "Centang seluruh tindakan perbaikan yang diperlukan untuk "
                    "menambal celah keamanan."
                ),
            },
        ],
        "log_sistem": (
            "[SYSTEM AUDIT LOG - LAPTOP-FINANCE-04]\n"
            "Antivirus: ACTIVE (Green) | Virus DB: Up-to-date\n"
            "OS Patch Status: CRITICAL UPDATE PENDING (Delayed: 47 Days)\n"
            "Missing Patches: KB5034441, KB5634763, KB5635853 (3 Security Updates behind)\n"
            "Threat Intel Alert: CVE-2024-XXXX is ACTIVELY EXPLOITED in the wild!"
        ),
        "tindakan_benar": [
            "Pasang pembaruan keamanan kritis sekarang",
            "Lakukan restart sistem segera setelah instalasi update selesai",
        ],
        "kesalahpahaman": [
            "Abaikan karena status antivirus sudah hijau",
            "Matikan notifikasi Windows Update agar tidak mengganggu",
            "Instal antivirus kedua sebagai pengganti update",
        ],
        "flag": "MPBL{p4tch_kritis_dan_r3st4rt_w4j1b}",
        "langkah_pemulihan": [
            "Pasang pembaruan keamanan kritis (KB5034441, KB5634763, KB5635853) untuk menutup celah CVE.",
            "Restart laptop segera agar tambalan keamanan pada sistem operasi aktif sepenuhnya.",
            "Pastikan tidak ada lagi pembaruan keamanan kritis yang tertunda.",
        ],
    },
]
