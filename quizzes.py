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
        "desktop": {},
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
            "caller_name": "CS Keamanan Bank",
            "caller_number": "+62 812-9988-4410",
            "initial_hint": (
                "Ketuk setiap kotak percakapan telepon & notifikasi SMS di layar HP untuk memeriksa kejanggalan."
            ),
            "bubbles": [
                {
                    "id": "b_num",
                    "type": "caller_info",
                    "speaker": "Panggilan Suara Masuk",
                    "text": "CS Keamanan Bank · +62 812-9988-4410 (Nomor HP Pribadi)",
                    "badge": "Ketuk Cek Nomor",
                    "unlocks": ["mobile_num"],
                    "hint": "Call center resmi bank menggunakan nomor pendek khusus (14000 / 1500xxx), bukan nomor HP pribadi.",
                },
                {
                    "id": "b_data",
                    "type": "speech",
                    "speaker": "🗣️ Penelepon:",
                    "text": "“Halo Bapak/Ibu Budi, kartu Anda berakhiran **** 4821 terdeteksi transaksi Rp 8.500.000!”",
                    "badge": "Ketuk Cek Ucapan",
                    "unlocks": ["leaked_info"],
                    "hint": "Nama & 4 digit akhir kartu bisa berasal dari kebocoran data, bukan bukti resmi dari bank.",
                },
                {
                    "id": "b_timer",
                    "type": "timer",
                    "speaker": "⏳ Tekanan Waktu:",
                    "text": "“Selesaikan verifikasi dalam 5 menit (04:58) atau saldo rekening Anda langsung hangus!”",
                    "badge": "Ketuk Cek Waktu",
                    "unlocks": ["time_limit"],
                    "hint": "Batas waktu 5 menit sengaja dibuat agar korban panik dan tidak sempat berpikir jernih.",
                },
                {
                    "id": "b_otp",
                    "type": "sms",
                    "speaker": "💬 SMS Masuk — BANK-OTP:",
                    "text": "Kode OTP Anda: 849201 (RAHASIA). Penelepon meminta Anda membacakan kode ini sekarang.",
                    "badge": "Ketuk Cek SMS",
                    "unlocks": ["ask_otp"],
                    "hint": "Bank resmi tidak pernah meminta kode OTP (baik seluruhnya maupun sebagian) dengan alasan apa pun.",
                },
                {
                    "id": "b_forbid",
                    "type": "speech_warn",
                    "speaker": "🗣️ Penelepon:",
                    "text": "“Jangan tutup telepon ini atau menghubungi nomor lain selama proses pembatalan!”",
                    "badge": "Ketuk Cek Larangan",
                    "unlocks": ["forbid_hangup"],
                    "hint": "Pelaku melarang menutup telepon agar Anda tidak mengecek langsung ke saluran resmi bank.",
                },
            ],
            "progress": {
                "step1_title": "Memutus panggilan telepon mencurigakan...",
                "step1_desc": "Menutup telepon dari +62 812-9988-4410 tanpa memberikan kode OTP.",
                "step2_title": "Menghubungi Call Center resmi di belakang kartu...",
                "step2_desc": "Memastikan kondisi rekening aman lewat saluran resmi bank.",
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

]
