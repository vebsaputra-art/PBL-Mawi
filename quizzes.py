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
        "desktop": {
            "clock": "10:15",
            "initial_hint": (
                "Mulai dengan memeriksa ikon Proteksi: Aktif dan notifikasi "
                "Pembaruan Sistem di layar laptop."
            ),
            "toast": {
                "title": "Pembaruan Sistem",
                "text": "Pembaruan keamanan penting tersedia untuk perangkat ini.",
                "open_label": "Lihat pembaruan",
                "opens": "win_update",
            },
            "taskbar": [
                {
                    "id": "btn_av",
                    "icon": "shield",
                    "label": "Proteksi: Aktif",
                    "opens": "win_av",
                },
                {
                    "id": "btn_update",
                    "dot": True,
                    "label": "Pembaruan Sistem",
                    "clean_label": "Sistem Terkini",
                    "opens": "win_update",
                },
            ],
            "windows": [
                {
                    "id": "win_av",
                    "title": "Keamanan Perangkat",
                    "status_box": {
                        "type": "ok",
                        "text": "Perangkat dalam kondisi terlindungi",
                    },
                    "rows": [
                        {"label": "Perlindungan virus & ancaman", "value": "Definisi terbaru", "bold": True},
                        {"label": "Pemindaian terakhir", "value": "Hari ini · 0 ancaman", "bold": False},
                    ],
                    "note": (
                        "Panel ini hanya melaporkan pemindaian dan definisi virus, "
                        "bukan status pembaruan sistem operasi."
                    ),
                    "unlocks_on_open": ["av_def"],
                    "hint_after": (
                        "Antivirus hanya memeriksa definisi virus. Cek juga menu Pembaruan Sistem."
                    ),
                },
                {
                    "id": "win_update",
                    "title": "Pembaruan Sistem",
                    "badge": "Pembaruan Keamanan Kritis",
                    "headline": "KB5034441 & 2 paket lain",
                    "detail_btn": "Lihat detail",
                    "detail_text": (
                        "Rincian kerentanan: Menambal celah eksekusi kode jarak jauh pada "
                        "komponen sistem. Status ancaman: celah sudah dieksploitasi secara aktif."
                    ),
                    "rows": [
                        {"label": "Durasi penundaan", "value": "Tertunda 47 hari", "bold": True},
                        {"label": "Antrean pemasangan", "value": "3 pembaruan tertinggal", "bold": True},
                    ],
                    "unlocks_on_open": ["critical_label", "delayed_47", "behind_3"],
                    "unlocks_on_detail": ["active_exploit"],
                    "hint_before_detail": (
                        "Klik 'Lihat detail' di jendela Pembaruan Sistem untuk memeriksa tingkat risikonya."
                    ),
                },
            ],
            "progress": {
                "step1_title": "Memasang 3 pembaruan keamanan...",
                "step1_desc": "Mengunduh dan memasang pembaruan sistem operasi.",
                "step2_title": "Memulai ulang laptop...",
                "step2_desc": "Menerapkan tambalan keamanan pada sistem operasi.",
            },
        },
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
            "status_ok": "Pembaruan terpasang & laptop telah di-restart",
            "prompt": "Aktifkan pencegahan berikut agar pembaruan keamanan tidak tertunda lagi:",
            "label_toggle": "Unduh & pasang pembaruan keamanan secara otomatis",
            "jam_aktif": "Jam aktif: 08.00 - 21.00 (restart otomatis hanya di luar jam kerja)",
            "ringkasan": (
                "Pembaruan keamanan terpasang, laptop sudah di-restart, dan pembaruan "
                "otomatis aktif agar celah serupa tidak tertunda lagi."
            ),
        },
    },
    {
        "id": 2,
        "mode": "email_sim",
        "judul": "Password dan MFA",
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "Password yang panjang dan unik sudah cukup, MFA tidak diperlukan.",
        "skenario": (
            "Pengguna menerima peringatan kebocoran data. Ada login dari perangkat asing "
            "ke akun emailnya, padahal passwordnya sangat kuat."
        ),
        "bukti": [
            {"id": "leak_other", "teks": "Data layanan lain bocor"},
            {"id": "foreign_login", "teks": "Login berhasil dari perangkat asing"},
            {"id": "reused_3", "teks": "Password yang sama dipakai di 3 akun"},
            {"id": "mfa_off", "teks": "MFA nonaktif"},
            {"id": "strong_no_stop", "teks": "Password kuat tidak mencegah login tersebut"},
        ],
        "tindakan_benar": "Mengganti password unik di tiap akun penting dan mengaktifkan MFA",
        "kesalahpahaman": [
            "Menganggap password kuat sudah cukup",
            "Mengganti password hanya di akun yang bocor",
            "Mengganti password email tanpa mengaktifkan MFA",
        ],
        "email_sim": {
            "account": "pengguna@kampus.ac.id",
            "initial_hint": (
                "Notifikasi email baru muncul di kotak masuk. Klik notifikasi atau pilih pesan "
                "di daftar email untuk memeriksa seluruh bukti."
            ),
            "emails": [
                {
                    "id": "mail_leak",
                    "sender": "BelanjaKita Security",
                    "email": "security@belanjakita.example",
                    "subject": "Pemberitahuan Kebocoran Data Layanan",
                    "time": "09:40",
                    "preview": "Basis data pengguna layanan kami mengalami kebocoran...",
                    "toast_title": "Email Masuk · BelanjaKita Security",
                    "toast_text": "Pemberitahuan Kebocoran Data Layanan",
                    "badge": "Kebocoran Data",
                    "meta": [
                        {"label": "Sumber kebocoran", "value": "Layanan BelanjaKita (minggu lalu)"},
                        {"label": "Data terdampak", "value": "Email dan kata sandi akun"},
                    ],
                    "body": (
                        "Kami menginformasikan bahwa basis data pengguna pada layanan BelanjaKita "
                        "mengalami kebocoran minggu lalu. Segera periksa akun lain yang mungkin terdampak."
                    ),
                    "inspect_btn": "Periksa kecocokan password akun Anda",
                    "inspect_result": (
                        "Hasil audit: Password 16 karakter yang ikut bocor ternyata dipakai "
                        "sama di 3 akun penting (Email Utama, Portal Akademik, dan Dompet Digital)."
                    ),
                    "unlocks_on_open": ["leak_other"],
                    "unlocks_on_inspect": ["reused_3"],
                    "hint_before_inspect": (
                        "Klik 'Periksa kecocokan password akun Anda' di dalam pesan untuk melihat akun yang memakai password sama."
                    ),
                    "hint_after": "Periksa juga pesan peringatan login dari perangkat asing di kotak masuk.",
                },
                {
                    "id": "mail_login",
                    "sender": "Keamanan Akun Email",
                    "email": "noreply@kampus.ac.id",
                    "subject": "Peringatan: Login berhasil dari perangkat asing",
                    "time": "09:52",
                    "preview": "Terdeteksi login baru dari perangkat Linux (IP tidak dikenal)...",
                    "toast_title": "Notifikasi Keamanan · Email Kampus",
                    "toast_text": "Login berhasil dari perangkat asing (Linux)",
                    "badge": "Perangkat Asing",
                    "meta": [
                        {"label": "Perangkat", "value": "Linux · IP tidak dikenal (03:14)"},
                        {"label": "Status akses", "value": "Login berhasil"},
                        {"label": "Status MFA", "value": "Nonaktif"},
                    ],
                    "body": (
                        "Akun email Anda baru saja diakses dari perangkat yang belum pernah "
                        "digunakan sebelumnya."
                    ),
                    "inspect_btn": "Analisis penyebab login berhasil",
                    "inspect_result": (
                        "Password Anda memang kuat (16 karakter kompleks), tetapi karena password cocok "
                        "dengan data bocor dan MFA nonaktif, sistem tetap mengizinkan login."
                    ),
                    "unlocks_on_open": ["foreign_login", "mfa_off"],
                    "unlocks_on_inspect": ["strong_no_stop"],
                    "hint_before_inspect": (
                        "Klik 'Analisis penyebab login berhasil' di dalam pesan untuk mengetahui mengapa password kuat tetap tembus."
                    ),
                    "hint_after": "Buka pesan kebocoran data di kotak masuk jika masih ada bukti yang belum terkumpul.",
                },
            ],
            "progress": {
                "step1_title": "Mengganti password unik di 3 akun penting...",
                "step1_desc": "Menerapkan password berbeda untuk Email, Portal Akademik, dan Dompet Digital.",
                "step2_title": "Memutus sesi perangkat asing...",
                "step2_desc": "Menyiapkan pengaturan autentikasi dua faktor (MFA).",
            },
        },
        "aksi": [
            {
                "id": "unique_pw_mfa",
                "label": "Mengganti password unik di tiap akun penting dan mengaktifkan MFA",
                "benar": True,
            },
            {
                "id": "trust_strong_pw",
                "label": "Menganggap password kuat sudah cukup dan biarkan saja",
                "benar": False,
                "konsekuensi_judul": "Notifikasi Masuk: Pelaku Mengakses Akun Lagi",
                "konsekuensi_teks": (
                    "Password yang panjang tetap bisa dipakai login karena sudah bocor dari layanan lain. "
                    "Perangkat asing kembali masuk ke email dan mengakses dua akun penting lainnya."
                ),
            },
            {
                "id": "change_leaked_only",
                "label": "Mengganti password hanya di akun layanan yang bocor",
                "benar": False,
                "konsekuensi_judul": "Notifikasi Masuk: Email & Akun Lain Dibobol",
                "konsekuensi_teks": (
                    "Akun layanan yang bocor memang diperbarui, tetapi email dan 2 akun lain "
                    "masih memakai password lama yang sama sehingga tetap berhasil dimasuki."
                ),
            },
            {
                "id": "change_no_mfa",
                "label": "Mengganti password email saja tanpa mengaktifkan MFA",
                "benar": False,
                "konsekuensi_judul": "Notifikasi Masuk: Akun Tetap Rentan Tanpa MFA",
                "konsekuensi_teks": (
                    "Dua akun lain yang memakai password sama tetap terancam, dan tanpa MFA "
                    "siapa pun yang memperoleh password tetap dapat masuk dari perangkat asing."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Pengaturan Keamanan Akun > Autentikasi Dua Faktor (MFA)",
            "status_ok": "Password unik sudah diterapkan pada 3 akun penting",
            "prompt": "Aktifkan verifikasi tambahan berikut agar akun tidak bisa dimasuki hanya dengan password:",
            "label_toggle": "Wajibkan kode MFA saat login dari perangkat baru",
            "jam_aktif": "Setiap login baru akan meminta kode 6 digit dari aplikasi autentikator.",
            "ringkasan": (
                "Password unik telah diterapkan di tiap akun penting dan MFA aktif sehingga "
                "login dari perangkat asing tertahan."
            ),
        },
    },
    {
        "id": 3,
        "mode": "mobile_wifi_sim",
        "judul": "Wi-Fi Publik",
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "Wi-Fi publik yang berpassword aman dipakai untuk mobile banking.",
        "skenario": (
            "Di sebuah kafe ada dua jaringan bernama hampir sama. Satu berpassword, "
            "satu terbuka dengan sinyal terkuat dan meminta password email di halaman login."
        ),
        "bukti": [
            {"id": "similar_ssid", "teks": "Dua jaringan bernama mirip"},
            {"id": "open_strongest", "teks": "Jaringan terbuka bersinyal terkuat"},
            {"id": "shared_pw", "teks": "Password dibagikan ke semua pelanggan"},
            {"id": "portal_email_pw", "teks": "Portal meminta password email"},
            {"id": "invalid_cert", "teks": "Peringatan sertifikat tidak valid"},
        ],
        "tindakan_benar": "Memakai data seluler (atau VPN tepercaya) untuk mobile banking",
        "kesalahpahaman": [
            "Menyamakan Wi-Fi berpassword dengan aman",
            "Memilih jaringan berdasarkan kekuatan sinyal",
            "Mengabaikan peringatan sertifikat",
        ],
        "wifi_sim": {
            "cafe_name": "KopiSudut",
            "initial_hint": (
                "Periksa daftar jaringan Wi-Fi di layar ponsel, buka portal login, "
                "lalu cek aplikasi Mobile Banking untuk mengumpulkan seluruh bukti."
            ),
            "networks": [
                {
                    "id": "wifi_open",
                    "ssid": "KopiSudut_FREE",
                    "security": "Terbuka (Tanpa Password)",
                    "locked": False,
                    "bars": 4,
                    "signal_label": "Sinyal terkuat (Penuh)",
                    "detail": (
                        "Jaringan terbuka tanpa password dengan sinyal paling kuat di kafe. "
                        "Membuka halaman login tambahan (captive portal)."
                    ),
                    "unlocks": ["similar_ssid", "open_strongest"],
                },
                {
                    "id": "wifi_pw",
                    "ssid": "KopiSudut_Guest",
                    "security": "Berpassword (WPA2)",
                    "locked": True,
                    "bars": 2,
                    "signal_label": "Sinyal sedang",
                    "detail": (
                        "Password Wi-Fi 'kopisudut2026' tertulis di papan kasir dan dibagikan "
                        "ke semua pelanggan kafe yang datang."
                    ),
                    "unlocks": ["similar_ssid", "shared_pw"],
                },
            ],
            "portal": {
                "url": "http://portal.kopisudut-login.net",
                "heading": "Selamat Datang di Wi-Fi Gratis Kafe",
                "note": "Masukkan email dan password email Anda untuk mengakses internet gratis.",
                "inspect_btn": "Periksa permintaan halaman login",
                "inspect_text": (
                    "Halaman login Wi-Fi publik tidak seharusnya meminta password email pribadi. "
                    "Ini merupakan ciri halaman jebakan (credential harvesting)."
                ),
                "unlocks": ["portal_email_pw"],
            },
            "banking": {
                "app_name": "BankKita Mobile",
                "url": "m.bankkita.co.id",
                "cert_title": "Peringatan Sertifikat Tidak Valid",
                "cert_text": (
                    "Sertifikat keamanan untuk m.bankkita.co.id tidak cocok dengan penerbit resmi. "
                    "Lalu lintas berisiko disadap oleh pihak di tengah jaringan."
                ),
                "unlocks": ["invalid_cert"],
            },
            "progress": {
                "step1_title": "Memutuskan sambungan Wi-Fi publik...",
                "step1_desc": "Menonaktifkan Wi-Fi kafe dan beralih ke jaringan seluler pribadi.",
                "step2_title": "Memverifikasi koneksi BankKita Mobile...",
                "step2_desc": "Memastikan sertifikat HTTPS valid melalui data seluler 4G.",
            },
        },
        "aksi": [
            {
                "id": "use_cellular_vpn",
                "label": "Memakai data seluler (atau VPN tepercaya) untuk mobile banking",
                "benar": True,
            },
            {
                "id": "use_pw_wifi",
                "label": "Tetap memakai Wi-Fi kafe yang berpassword untuk transaksi",
                "benar": False,
                "konsekuensi_judul": "Jaringan Bersama Tetap Rentan Disadap",
                "konsekuensi_teks": (
                    "Password Wi-Fi kafe dibagikan ke semua pengunjung, sehingga pengguna lain "
                    "berada di jaringan yang sama dan tetap dapat memantau lalu lintas sesi Anda."
                ),
            },
            {
                "id": "pick_strongest",
                "label": "Memilih Wi-Fi terbuka karena sinyalnya paling kuat",
                "benar": False,
                "konsekuensi_judul": "Terjebak Hotspot Palsu (Evil Twin)",
                "konsekuensi_teks": (
                    "Sinyal terkuat berasal dari titik akses tiruan yang sengaja dibuat lebih kuat "
                    "untuk memancing pengguna dan mencuri password email di portal login."
                ),
            },
            {
                "id": "ignore_cert",
                "label": "Mengabaikan peringatan sertifikat dan lanjut membuka mobile banking",
                "benar": False,
                "konsekuensi_judul": "Data Transaksi Dicegat (Man-in-the-Middle)",
                "konsekuensi_teks": (
                    "Mengabaikan sertifikat tidak valid membiarkan perantara membaca PIN dan data "
                    "transaksi mobile banking secara langsung."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Pengaturan Jaringan > Keamanan Transaksi",
            "status_ok": "Terhubung melalui Data Seluler 4G · Sertifikat Bank Valid",
            "prompt": "Aktifkan perlindungan berikut agar ponsel tidak otomatis tersambung ke Wi-Fi publik:",
            "label_toggle": "Nonaktifkan sambung otomatis Wi-Fi publik saat memakai aplikasi sensitif",
            "jam_aktif": "Aplikasi mobile banking hanya berjalan aman di data seluler atau VPN tepercaya.",
            "ringkasan": (
                "Transaksi dipindahkan ke data seluler pribadi dengan sertifikat bank tervalidasi "
                "serta sambung otomatis Wi-Fi publik dimatikan."
            ),
        },
    }, 
          {
        "id": 4,
        "mode": "call_sim",
        "judul": 'Telepon "Bank"',
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "Penelepon yang tahu nama dan data kita pasti benar-benar dari bank.",
        "skenario": (
            "Penelepon mengaku dari bank, menyebut nama dan 4 digit akhir kartu, "
            "menekan dengan batas waktu 5 menit, lalu meminta kode OTP."
        ),
        "bukti": [
            {"id": "mobile_num", "teks": "Menggunakan nomor seluler biasa"},
            {"id": "leaked_info", "teks": "Menyebut data pribadi (bisa dari kebocoran data)"},
            {"id": "time_limit", "teks": "Memberi tekanan waktu batas 5 menit"},
            {"id": "ask_otp", "teks": "Meminta kode OTP rahasia"},
            {"id": "forbid_hangup", "teks": "Melarang menutup telepon dan menghubungi bank"},
        ],
        "tindakan_benar": "Menutup telepon dan menghubungi call center resmi dari nomor di kartu",
        "kesalahpahaman": [
            "Percaya karena penelepon tahu data",
            "Memberi sebagian OTP",
            "Memverifikasi lewat saluran yang dikendalikan penelepon",
        ],
        "call_sim": {
            "caller_name": "CS Bank (Tidak dikenal)",
            "caller_number": "+62 812-9988-4410",
            "initial_hint": (
                "Angkat panggilan lalu periksa tiap catatan percakapan dan SMS yang masuk."
            ),
            "bubbles": [
                {
                    "id": "b_num",
                    "type": "caller_info",
                    "speaker": "Nomor pemanggil",
                    "text": "+62 812-9988-4410 (nomor seluler pribadi)",
                    "badge": "Periksa",
                    "unlocks": ["mobile_num"],
                    "hint": "Call center resmi bank umumnya memakai nomor layanan pendek (seperti 14000 / 1500xxx), bukan nomor HP pribadi.",
                },
                {
                    "id": "b_data",
                    "type": "speech",
                    "speaker": "Penelepon",
                    "text": "\"Halo Bapak/Ibu Budi, kartu Anda yang berakhiran 4821 ada transaksi Rp 8.500.000.\"",
                    "badge": "Periksa",
                    "unlocks": ["leaked_info"],
                    "hint": "Nama dan 4 digit akhir kartu bisa didapat dari kebocoran data, jadi belum tentu benar-benar dari bank.",
                },
                {
                    "id": "b_timer",
                    "type": "timer",
                    "speaker": "Penelepon (mendesak)",
                    "text": "\"Harus dikonfirmasi dalam 5 menit (04:58) atau rekening Anda langsung diblokir permanen.\"",
                    "badge": "Periksa",
                    "unlocks": ["time_limit"],
                    "hint": "Batas waktu sempit dipakai supaya korban panik dan tidak sempat mengecek ulang.",
                },
                {
                    "id": "b_otp",
                    "type": "sms",
                    "speaker": "SMS · BANK-OTP",
                    "text": "Kode OTP Anda: 849201 (rahasia). Penelepon meminta kode ini dibacakan sekarang.",
                    "badge": "Periksa",
                    "unlocks": ["ask_otp"],
                    "hint": "Bank tidak pernah meminta kode OTP lewat telepon, baik penuh maupun sebagian.",
                },
                {
                    "id": "b_forbid",
                    "type": "speech_warn",
                    "speaker": "Penelepon",
                    "text": "\"Jangan tutup telepon ini dan jangan hubungi nomor lain selama proses pembatalan.\"",
                    "badge": "Periksa",
                    "unlocks": ["forbid_hangup"],
                    "hint": "Larangan menutup telepon mencegah korban mengecek kebenaran lewat saluran resmi bank.",
                },
            ],
            "progress": {
                "step1_title": "Menutup panggilan mencurigakan...",
                "step1_desc": "Panggilan dari +62 812-9988-4410 diakhiri tanpa memberikan OTP.",
                "step2_title": "Menghubungi call center resmi...",
                "step2_desc": "Konfirmasi dilakukan lewat nomor yang tertera di belakang kartu.",
            },
        },
        "aksi": [
            {
                "id": "hangup_call_center",
                "label": "Menutup telepon dan menghubungi call center resmi dari nomor di kartu",
                "benar": True,
            },
            {
                "id": "believe_data",
                "label": "Percaya karena penelepon tahu nama dan 4 digit akhir kartu",
                "benar": False,
                "konsekuensi_judul": "Rekening Dibobol Lewat Rekayasa Sosial",
                "konsekuensi_teks": (
                    "Data seperti nama dan 4 digit kartu bisa didapat dari kebocoran data. "
                    "Mempercayai penelepon membuat pelaku leluasa mengambil alih akun Anda."
                ),
            },
            {
                "id": "give_partial_otp",
                "label": "Memberikan sebagian kode OTP saja agar terasa aman",
                "benar": False,
                "konsekuensi_judul": "Kode OTP Berhasil Disalahgunakan",
                "konsekuensi_teks": (
                    "Memberikan sebagian OTP tetap sangat berbahaya dan mempermudah pelaku "
                    "menyelesaikan pengambilalihan transaksi di akun bank Anda."
                ),
            },
            {
                "id": "verify_caller_channel",
                "label": "Memverifikasi lewat nomor atau saluran yang diberikan penelepon",
                "benar": False,
                "konsekuensi_judul": "Terjebak Saluran Palsu Milik Penipu",
                "konsekuensi_teks": (
                    "Saluran komunikasi yang diberikan oleh penelepon sepenuhnya dikendalikan "
                    "oleh pelaku untuk mengelabui korban."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Pengaturan Keamanan Telepon & Perbankan",
            "status_ok": "Panggilan ditutup · Terverifikasi lewat Call Center Resmi",
            "prompt": "Aktifkan perlindungan berikut agar terhindar dari penipuan telepon:",
            "label_toggle": "Aktifkan blokir panggilan spam & peringatan anti-berbagi OTP",
            "jam_aktif": "Ingat: Bank tidak pernah meminta PIN, password, atau kode OTP lewat telepon.",
            "ringkasan": (
                "Panggilan mencurigakan diputus, verifikasi dilakukan lewat nomor resmi di kartu, "
                "dan blokir panggilan spam diaktifkan."
            ),
        },
    },
    {
        "id": 5,
        "mode": "qr_sim",
        "judul": "QR Code",
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "QR code pasti aman karena hanya berupa gambar.",
        "skenario": (
            "Stiker QR pembayaran parkir ditempel di tiang. Tepinya terkelupas dan menutupi "
            "QR lain, lalu mengarah ke situs tidak resmi yang meminta data kartu dan pemasangan file APK."
        ),
        "bukti": [
            {"id": "stiker_tumpuk", "teks": "Stiker menutupi QR lain"},
            {"id": "fake_domain", "teks": "Domain tujuan tidak resmi"},
            {"id": "ask_cvv", "teks": "Meminta data kartu termasuk CVV"},
            {"id": "no_identity", "teks": "Tidak ada identitas pengelola"},
            {"id": "force_apk", "teks": "Memaksa memasang APK"},
        ],
        "tindakan_benar": "Tidak memindai, membayar lewat loket atau aplikasi resmi, dan melaporkan stiker",
        "kesalahpahaman": [
            "Menganggap QR pasti aman karena hanya gambar",
            "Memasang aplikasi APK dari tautan QR",
            "Menganggap ponsel lain otomatis aman memindai QR tersebut",
        ],
        "qr_sim": {
            "location_label": "Tiang Parkir · Zona B3",
            "initial_hint": (
                "Cek kondisi fisik stiker QR dan bagian bawah papan dulu, lalu buka tab Pratinjau tautan."
            ),
            "peel": {
                "badge": "Kondisi stiker",
                "edu_title": "Stiker menumpuk",
                "edu_text": (
                    "QR menyimpan teks atau alamat web. Modus umum di tempat parkir adalah menempel "
                    "stiker baru di atas QR asli supaya pembayaran diarahkan ke halaman palsu."
                ),
                "unlocks": ["stiker_tumpuk"],
            },
            "identity": {
                "title": "Identitas pengelola",
                "rows": [
                    {"label": "Nama pengelola", "value": "Tidak tercantum"},
                    {"label": "Logo resmi", "value": "Tidak ada"},
                    {"label": "Kontak bantuan", "value": "Kosong"},
                ],
                "edu_title": "Papan tanpa identitas",
                "edu_text": (
                    "Stiker pembayaran resmi biasanya memuat nama pengelola, logo layanan resmi, "
                    "dan nomor kontak bila terjadi kendala transaksi."
                ),
                "unlocks": ["no_identity"],
            },
            "xray": {
                "url_scheme": "http://",
                "url_host": "bayar-parkir-cepat.top",
                "url_path": "/pay?slot=b3",
                "url_official_hint": "Alamat pembayaran resmi seharusnya menggunakan HTTPS dan domain resmi pengelola.",
                "url_edu_title": "Isi QR sama di semua ponsel",
                "url_edu_text": (
                    "Ponsel merek lain tetap membaca alamat web yang sama dari kode QR ini, "
                    "jadi berpindah perangkat tidak membuat tautannya aman."
                ),
                "cvv_edu_title": "Permintaan CVV kartu",
                "cvv_edu_text": (
                    "CVV adalah 3 digit kode pengaman di belakang kartu. Jangan memasukkannya ke "
                    "halaman yang sumbernya tidak jelas."
                ),
                "apk_name": "ParkirPay_v2.apk",
                "apk_size": "8,4 MB",
                "apk_perms": "Baca SMS, akses kontak, pasang aplikasi lain",
                "apk_edu_title": "Unduhan file APK",
                "apk_edu_text": (
                    "Pembayaran parkir resmi tidak meminta pengguna memasang APK dari browser. "
                    "Aplikasi di luar toko resmi berisiko menyadap SMS atau OTP."
                ),
                "unlocks_domain": ["fake_domain"],
                "unlocks_cvv": ["ask_cvv"],
                "unlocks_apk": ["force_apk"],
            },
            "progress": {
                "step1_title": "Menutup pratinjau tautan...",
                "step1_desc": "Stiker tidak dipindai dan file APK tidak dipasang.",
                "step2_title": "Membayar lewat loket & melapor...",
                "step2_desc": "Pembayaran diselesaikan melalui loket resmi dan stiker dilaporkan ke petugas.",
            },
        },
        "aksi": [
            {
                "id": "no_scan_official_report",
                "label": "Tidak memindai, membayar lewat loket atau aplikasi resmi, dan melaporkan stiker",
                "benar": True,
            },
            {
                "id": "assume_qr_safe",
                "label": "Tetap memindai karena QR hanya berupa gambar yang tidak mungkin berbahaya",
                "benar": False,
                "konsekuensi_judul": "Terseret ke Situs Jebakan",
                "konsekuensi_teks": (
                    "QR menyimpan tautan terenkode. Saat dipindai, ponsel langsung diarahkan ke "
                    "bayar-parkir-cepat.top yang dirancang mencuri data kartu dan CVV Anda."
                ),
            },
            {
                "id": "install_apk_qr",
                "label": "Memasang file ParkirPay_v2.apk dari tautan QR agar parkir cepat selesai",
                "benar": False,
                "konsekuensi_judul": "Perangkat Terinfeksi Malware Pencuri OTP",
                "konsekuensi_teks": (
                    "File APK di luar toko aplikasi resmi meminta izin baca SMS dan kontak. "
                    "Malware dapat menyadap kode OTP perbankan dan mengambil alih akun Anda."
                ),
            },
            {
                "id": "try_other_phone",
                "label": "Memindai QR tersebut memakai ponsel lain karena dianggap otomatis aman",
                "benar": False,
                "konsekuensi_judul": "Semua Ponsel Tetap Mengarah ke Ancaman yang Sama",
                "konsekuensi_teks": (
                    "Tautan berbahaya tertanam di dalam QR, bukan di satu ponsel tertentu. "
                    "Ponsel lain tetap membuka situs palsu yang sama dan ikut terancam."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Kebiasaan Aman Memindai QR Code",
            "status_ok": "Stiker dilaporkan · Pembayaran lewat loket/aplikasi resmi",
            "prompt": "Aktifkan perlindungan berikut sebelum memindai QR di ruang publik:",
            "label_toggle": "Selalu pratinjau URL & matikan buka tautan QR otomatis",
            "jam_aktif": "Cek fisik stiker, pastikan identitas pengelola jelas, dan jangan pernah install APK dari QR.",
            "ringkasan": (
                "Stiker QR palsu tidak dipindai, pembayaran dialihkan ke loket/aplikasi resmi, "
                "stiker dilaporkan ke pengelola, serta mode pratinjau URL diaktifkan."
            ),
        },
    },
    {
        "id": 6,
        "mode": "hash_sim",
        "judul": "Unduhan & Verifikasi Hash",
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "Kalau antivirus tidak menolak file unduhan, file itu pasti aman dan tidak perlu diperiksa hash-nya.",
        "skenario": (
            "Installer diunduh dari situs mirror. Hash hasil unduhan tidak cocok dengan hash "
            "di situs resmi, dan ukuran file lebih besar."
        ),
        "bukti": [
            {"id": "from_mirror", "teks": "File dari mirror, bukan situs resmi"},
            {"id": "official_hash_avail", "teks": "Hash resmi tersedia di situs pengembang"},
            {"id": "hash_mismatch", "teks": "Hash file tidak cocok"},
            {"id": "size_larger", "teks": "Ukuran file lebih besar"},
            {"id": "mirror_hash_trap", "teks": "Hash di halaman mirror cocok tetapi sumbernya tidak tepercaya"},
        ],
        "tindakan_benar": "Menghapus file, mengunduh ulang dari situs resmi, dan memverifikasi dengan hash resmi",
        "kesalahpahaman": [
            "Mengandalkan antivirus saja untuk menjamin keamanan file",
            "Menganggap hash yang berbeda adalah hal wajar",
            "Memercayai hash dari halaman mirror yang sama dengan file",
        ],
        "hash_sim": {
            "filename": "MediaApp_Setup_v4.2.exe",
            "official_domain": "pengembangresmi.example",
            "mirror_domain": "unduh-cepat-mirror.xyz",
            "official_size_mb": 42.0,
            "mirror_size_mb": 49.6,
            "official_hash": "a3f9c2814b70d52e91f84a6b30c7d9e2f1583a4b72c9e0d1648f2a9b3c5d7e14",
            "mirror_hash": "9d12b0448f3a19e7c502b6d8a41f73e90c2b58d1a46e93f0b72c48e15a6f5c8a",
            "initial_hint": (
                "Periksa tab Info file, Referensi hash, lalu jalankan sha256sum di tab Terminal."
            ),
            "edu_notes": {
                "origin": (
                    "Mirror dikelola pihak ketiga. Jika file di server tersebut diganti, pengguna "
                    "tidak tahu kecuali mengecek ke situs pengembang asli."
                ),
                "size": (
                    "Ukuran file lebih besar 7,6 MB dari rilis resmi. Selisih ukuran tanpa keterangan "
                    "versi baru perlu dicurigai sebagai tambahan file yang tidak diinginkan."
                ),
                "official_hash": (
                    "Hash SHA-256 resmi dari situs pengembang dipakai sebagai pembanding utama "
                    "untuk memastikan file belum berubah sejak dirilis."
                ),
                "mirror_hash": (
                    "Hash yang ditulis di halaman mirror yang sama dengan file tidak bisa dipercaya, "
                    "karena pihak yang mengubah file bisa ikut mengganti teks hash-nya."
                ),
                "mismatch": (
                    "Perubahan sekecil apa pun pada isi file akan menghasilkan nilai SHA-256 yang "
                    "jauh berbeda. Karena itu, hash yang tidak cocok tidak bisa dianggap wajar."
                ),
            },
            "progress": {
                "step1_title": "Menghapus installer dari mirror...",
                "step1_desc": "MediaApp_Setup_v4.2.exe dihapus tanpa dijalankan.",
                "step2_title": "Mengunduh ulang dari situs resmi...",
                "step2_desc": "File resmi (42,0 MB) diunduh dan nilai SHA-256 cocok 8/8 blok.",
            },
        },
        "aksi": [
            {
                "id": "delete_redownload_verify",
                "label": "Menghapus file, mengunduh ulang dari situs resmi, dan memverifikasi dengan hash resmi",
                "benar": True,
            },
            {
                "id": "trust_av_only",
                "label": "Langsung memasang installer karena antivirus menunjukkan 0 ancaman",
                "benar": False,
                "konsekuensi_judul": "Malware Baru Lolos dari Deteksi Antivirus",
                "konsekuensi_teks": (
                    "Antivirus umumnya mengandalkan tanda tangan ancaman yang sudah dikenal. "
                    "Installer hasil modifikasi (+7,6 MB) yang belum masuk basis data tetap bisa "
                    "lolos dan mengeksekusi kode berbahaya di sistem Anda."
                ),
            },
            {
                "id": "ignore_hash_diff",
                "label": "Menganggap perbedaan hash itu wajar dan tetap melanjutkan instalasi",
                "benar": False,
                "konsekuensi_judul": "Integritas File Gagal Diverifikasi",
                "konsekuensi_teks": (
                    "Untuk berkas rilis yang sama, hash SHA-256 tidak pernah berubah karena faktor "
                    "acak. Perbedaan karakter sekecil apa pun berarti isi file sudah berubah atau rusak."
                ),
            },
            {
                "id": "trust_mirror_hash",
                "label": "Memercayai file karena cocok dengan hash yang tertulis di halaman mirror",
                "benar": False,
                "konsekuensi_judul": "Terjebak Hash Palsu di Sumber yang Sama",
                "konsekuensi_teks": (
                    "Membandingkan file dengan hash dari halaman mirror yang sama tidak membuktikan "
                    "apa pun. Pelaku cukup mengganti file dan teks hash secara bersamaan."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Kebijakan Integritas Unduhan Perangkat",
            "status_ok": "File resmi terunduh (42,0 MB) · SHA-256 cocok (8/8 blok)",
            "prompt": "Aktifkan kebiasaan berikut sebelum menjalankan installer dari internet:",
            "label_toggle": "Wajib unduh dari situs resmi & cocokkan hash SHA-256 resmi",
            "jam_aktif": "Antivirus adalah lapisan tambahan, bukan pengganti verifikasi sumber dan integritas file.",
            "ringkasan": (
                "File mirror yang tidak cocok hash-nya dihapus, installer resmi diunduh ulang, "
                "hash SHA-256 terverifikasi identik 8/8 blok, dan kebijakan verifikasi diaktifkan."
            ),
        },
    },
    {
        "id": 7,
        "mode": "permission_sim",
        "judul": "Izin File",
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "Memberi aplikasi akses ke semua file itu tidak masalah selama aplikasinya populer.",
        "skenario": (
            "Aplikasi edit foto populer meminta akses semua file, kontak, dan mikrofon, "
            "padahal ada opsi akses foto tertentu saja. Ulasan terbaru melaporkan perilaku mencurigakan."
        ),
        "bukti": [
            {"id": "all_files_excess", "teks": "Akses semua file melebihi kebutuhan"},
            {"id": "contacts_irrelevant", "teks": "Permintaan kontak tidak relevan"},
            {"id": "mic_irrelevant", "teks": "Permintaan mikrofon tidak relevan"},
            {"id": "narrow_option", "teks": "Tersedia opsi izin yang lebih sempit"},
            {"id": "suspicious_reviews", "teks": "Ulasan terbaru mencurigakan"},
        ],
        "tindakan_benar": "Memilih akses foto tertentu saja dan menolak izin lainnya (prinsip izin minimum)",
        "kesalahpahaman": [
            "Menganggap aplikasi populer pasti aman",
            "Mengizinkan dulu dan mencabut nanti",
            "Merasa wajib menyetujui semua izin",
        ],
        "permission_sim": {
            "app_name": "FotoEdit",
            "app_stats": "4,7 bintang · 10 jt+ unduhan",
            "initial_hint": (
                "Periksa tiap permintaan izin pada tab Izin aplikasi, lalu cek tab Ulasan terbaru."
            ),
            "reviews": [
                {
                    "author": "rina_k",
                    "rating": "1/5",
                    "date": "2 hari lalu",
                    "text": "Setelah pembaruan terakhir, aplikasi minta akses kontak dan mikrofon padahal cuma buat potong foto.",
                },
                {
                    "author": "dimas_p",
                    "rating": "2/5",
                    "date": "4 hari lalu",
                    "text": "Kalau dibuka di latar belakang pemakaian data naik sendiri. Sebaiknya jangan kasih akses semua file.",
                },
            ],
            "notes": {
                "all_files": "Akses semua file membuka folder dokumen, PDF, tangkapan layar, dan arsip lain yang tidak dibutuhkan untuk mengedit foto.",
                "narrow": "Opsi 'Pilih foto tertentu' membatasi aplikasi hanya pada gambar yang memang ingin diedit.",
                "contacts": "Editor foto tidak memerlukan daftar kontak untuk menerapkan filter atau memotong gambar.",
                "mic": "Mengedit foto tidak membutuhkan mikrofon. Izin mikrofon hanya relevan jika aplikasi dipakai merekam audio atau video.",
                "reviews": "Jumlah unduhan besar tidak menjamin pembaruan terbaru bebas risiko. Ulasan terkini sering memunculkan laporan awal.",
            },
            "progress": {
                "step1_title": "Menerapkan izin foto tertentu saja...",
                "step1_desc": "Akses semua file dibatalkan dan diganti pilihan foto manual.",
                "step2_title": "Menolak izin kontak dan mikrofon...",
                "step2_desc": "FotoEdit hanya memiliki akses minimum sesuai kebutuhan.",
            },
        },
        "aksi": [
            {
                "id": "least_privilege",
                "label": "Memilih akses foto tertentu saja dan menolak izin lainnya (prinsip izin minimum)",
                "benar": True,
            },
            {
                "id": "trust_popular",
                "label": "Menyetujui semua izin karena aplikasinya populer dan banyak diunduh",
                "benar": False,
                "konsekuensi_judul": "Dokumen Pribadi & Kontak Ikut Terbaca",
                "konsekuensi_teks": (
                    "Popularitas aplikasi tidak menjamin pembaruan terbaru aman. Aplikasi kini bisa "
                    "membaca dokumen di penyimpanan, daftar kontak, dan merekam lewat mikrofon."
                ),
            },
            {
                "id": "allow_then_revoke",
                "label": "Mengizinkan semua dulu agar cepat terbuka, nanti baru dicabut",
                "benar": False,
                "konsekuensi_judul": "Data Sudah Sempat Diakses Saat Izin Aktif",
                "konsekuensi_teks": (
                    "Begitu izin disetujui, aplikasi dapat langsung membaca file dan kontak dalam "
                    "hitungan detik. Mencabut izin belakangan tidak menarik kembali data yang sudah keluar."
                ),
            },
            {
                "id": "think_required",
                "label": "Menyetujui semua izin karena mengira aplikasi tidak bisa berjalan tanpa itu",
                "benar": False,
                "konsekuensi_judul": "Izin Berlebihan Tidak Dibutuhkan Fitur Utama",
                "konsekuensi_teks": (
                    "Opsi foto tertentu sudah cukup untuk mengedit gambar. Menolak kontak dan "
                    "mikrofon tidak menghalangi fungsi utama edit foto."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Pengaturan Privasi & Izin Aplikasi",
            "status_ok": "Akses dibatasi ke foto tertentu · Kontak & mikrofon ditolak",
            "prompt": "Aktifkan pengingat berikut agar izin aplikasi tetap terkendali:",
            "label_toggle": "Tinjau ulang izin aplikasi & cabut akses yang tidak terpakai",
            "jam_aktif": "Berikan hanya izin yang benar-benar diperlukan oleh fitur yang Anda gunakan.",
            "ringkasan": (
                "FotoEdit dibatasi hanya pada foto terpilih, izin kontak dan mikrofon ditolak, "
                "dan peninjauan izin berkala diaktifkan."
            ),
        },
    },
    {
        "id": 8,
        "mode": "privacy_sim",
        "judul": "Privasi",
        "poin": 100,
        "penalti_salah": 25,
        "mitos": "Mode incognito membuat aktivitas browsing tidak terlihat oleh siapa pun.",
        "skenario": (
            "Pengguna mencari lowongan kerja baru lewat laptop kantor dengan mode incognito, "
            "padahal perangkat dipantau IT dan jaringan kantor mencatat log."
        ),
        "bukti": [
            {"id": "incognito_banner", "teks": "Banner incognito menyebut aktivitas tetap bisa terlihat"},
            {"id": "it_agent", "teks": "Ada agen monitoring dari IT kantor"},
            {"id": "dns_log", "teks": "Jaringan kantor mencatat log DNS"},
            {"id": "same_account", "teks": "Login memakai akun yang sama"},
            {"id": "free_vpn_claim", "teks": "VPN gratis mengklaim anonim sepenuhnya"},
        ],
        "tindakan_benar": "Memakai perangkat dan jaringan pribadi untuk urusan pribadi",
        "kesalahpahaman": [
            "Menyamakan incognito dengan anonim",
            "Menganggap menghapus riwayat cukup",
            "Menganggap VPN gratis membuat anonim",
        ],
        "privacy_sim": {
            "account": "budi@kantor.co.id",
            "target_site": "lowongankerja.example/karir",
            "initial_hint": (
                "Periksa keterangan di tab Incognito, chip akun, tab Perangkat kantor, "
                "dan tab Jaringan & VPN untuk mengumpulkan seluruh bukti."
            ),
            "dns_rows": [
                {"time": "10:12:04", "domain": "intranet.kantor.co.id", "status": "Tercatat"},
                {"time": "10:14:21", "domain": "lowongankerja.example", "status": "Tercatat"},
                {"time": "10:15:09", "domain": "karir-baru.example", "status": "Tercatat"},
            ],
            "notes": {
                "banner": "Incognito hanya tidak menyimpan riwayat, cookie, dan data form di perangkat lokal setelah jendela ditutup. Aktivitas tetap bisa terlihat oleh jaringan dan pengelola perangkat.",
                "account": "Saat tetap login dengan akun kantor atau akun yang sama, situs dan layanan tetap mengaitkan aktivitas browsing ke identitas tersebut.",
                "it_agent": "Laptop kantor yang dikelola organisasi biasanya dilengkapi agen monitoring. Pencatatan berjalan di tingkat sistem, sehingga tidak terhalang mode incognito.",
                "dns": "Router atau server DNS jaringan kantor mencatat daftar domain yang dikunjungi meski riwayat lokal browser dihapus atau memakai incognito.",
                "vpn": "Klaim 'anonim 100%' pada VPN gratis tidak bisa diandalkan. Layanan semacam itu tetap melihat lalu lintas Anda dan tidak menyembunyikan layar/proses dari agen IT di laptop kantor.",
            },
            "progress": {
                "step1_title": "Menutup tab incognito di laptop kantor...",
                "step1_desc": "Pencarian pribadi dihentikan dan tidak memasang VPN gratis.",
                "step2_title": "Beralih ke perangkat & jaringan pribadi...",
                "step2_desc": "Urusan pribadi diakses lewat ponsel pribadi dengan data seluler.",
            },
        },
        "aksi": [
            {
                "id": "use_personal_device_net",
                "label": "Memakai perangkat dan jaringan pribadi untuk urusan pribadi",
                "benar": True,
            },
            {
                "id": "trust_incognito",
                "label": "Melanjutkan pencarian karena mode incognito menyembunyikan aktivitas",
                "benar": False,
                "konsekuensi_judul": "Aktivitas Tetap Tercatat Kantor",
                "konsekuensi_teks": (
                    "Incognito tidak menyembunyikan lalu lintas dari jaringan kantor maupun agen "
                    "monitoring IT. Domain yang dikunjungi tetap muncul pada log perusahaan."
                ),
            },
            {
                "id": "clear_history_only",
                "label": "Menghapus riwayat browser saja setelah selesai membuka situs lowongan",
                "benar": False,
                "konsekuensi_judul": "Log DNS & Monitoring Tetap Tersimpan",
                "konsekuensi_teks": (
                    "Menghapus riwayat hanya membersihkan daftar di browser lokal. Catatan DNS di "
                    "jaringan kantor dan agen pemantau perangkat tidak ikut terhapus."
                ),
            },
            {
                "id": "install_free_vpn",
                "label": "Memasang VPN gratis di laptop kantor supaya benar-benar anonim",
                "benar": False,
                "konsekuensi_judul": "Risiko Tambahan & Tetap Terpantau IT",
                "konsekuensi_teks": (
                    "VPN gratis bukan jaminan anonim dan justru berisiko mencatat atau menjual "
                    "data lalu lintas Anda. Agen IT di laptop kantor juga tetap memantau perangkat."
                ),
            },
        ],
        "pencegahan": {
            "judul": "Pemisahan Aktivitas Kantor & Pribadi",
            "status_ok": "Tab ditutup · Aktivitas dipindahkan ke perangkat & data seluler pribadi",
            "prompt": "Aktifkan kebiasaan berikut untuk menjaga privasi aktivitas pribadi:",
            "label_toggle": "Gunakan perangkat dan jaringan pribadi untuk urusan di luar pekerjaan",
            "jam_aktif": "Incognito berguna untuk tidak menyimpan riwayat lokal, bukan untuk menjadi anonim di jaringan yang dikelola pihak lain.",
            "ringkasan": (
                "Aktivitas pribadi dihentikan dari laptop kantor, VPN gratis tidak dipasang, "
                "dan pemisahan perangkat serta jaringan pribadi diterapkan."
            ),
        },
    },

]
