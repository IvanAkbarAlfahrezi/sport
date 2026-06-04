import re

class NLPEngine:

    def __init__(self):
        # Database Pengetahuan Kebudayaan & Olahraga (Sudah Ditambah Olahraga Baru)
        self.knowledge = {
            "pencak silat": {
                "emoji": "🥋",
                "desc": "Seni bela diri asli Indonesia",
                "content": """
Pencak Silat merupakan seni bela diri tradisional asli Indonesia yang telah diakui oleh UNESCO sebagai Warisan Budaya Takbenda Dunia sejak tahun 2019. 

**Aspek Utama Pencak Silat:**
1. **Mental Spiritual:** Membentuk karakter, disiplin, dan budi pekerti luhur.
2. **Seni Budaya:** Gerakan yang diselaraskan dengan musik pengiring tradisional (kendang pencak).
3. **Bela Diri:** Teknik praktis untuk pertahanan diri menggunakan taktik hindaran, tangkisan, dan kuncian.
4. **Olahraga:** Difokuskan pada prestasi melalui pertandingan fisik, baik kategori tanding (tarung) maupun seni (jurus tunggal/ganda/regu).

**Teknik Dasar:** Kuda-kuda (sikap menapak kaki), pola langkah, pukulan, tendangan, tangkisan, guntingan, dan kuncian.
"""
            },
            "sepak bola": {
                "emoji": "⚽",
                "desc": "Olahraga tim populer",
                "content": """
Sepak bola merupakan cabang olahraga tim paling populer di Indonesia. Permainan ini melibatkan dua tim berlawanan dengan masing-masing 11 pemain di atas lapangan rumput dengan dimensi standar 90-120 meter.

**Aturan & Regulasi Utama:**
1. **Durasi:** Pertandingan berlangsung selama 2 x 45 menit, ditambah waktu cedera (*injury time*).
2. **Tujuan:** Memasukkan bola ke gawang lawan menggunakan seluruh anggota tubuh, kecuali tangan (khusus penjaga gawang diperbolehkan menggunakan tangan di dalam kotak penalti).
3. **Pelanggaran:** Penggunaan fisik yang berlebihan atau pelanggaran aturan dapat menghasilkan kartu kuning (peringatan) atau kartu merah (pengusiran dari lapangan).

**Teknik Dasar:** *Passing* (operan), *dribbling* (menggiring), *shooting* (menembak bola), dan *heading* (menyundul).
"""
            },
            "bulu tangkis": {
                "emoji": "🏸",
                "desc": "Olahraga prestasi dunia",
                "content": """
Bulu tangkis atau badminton adalah olahraga raket andalan Indonesia di kancah internasional. Indonesia dikenal sebagai salah satu kekuatan utama dunia yang secara konsisten menyumbang medali emas di ajang Olimpiade sejak tahun 1992.

**Sistem Pertandingan:**
1. **Kategori:** Terdiri dari tunggal (putra/putri), ganda (putra/putri), dan ganda campuran.
2. **Skor:** Menggunakan sistem *Rally Point* dengan target 21 poin per set. Pemenang ditentukan lewat keunggulan dua set (*Best of Three*).
3. **Karakteristik:** Memerlukan kecepatan motorik, ketangkasan refleks, koordinasi mata-tangan yang tinggi, serta stamina prima untuk mengejar kok (*shuttlecock*).

**Teknik Dasar:** *Service* (pendek/panjang), *clear/lob* (pukulan melambung), *drop shot* (pukulan tipis di net), dan *smash* (pukulan menukik tajam).
"""
            },
            "bola voli": {
                "emoji": "🏐",
                "desc": "Olahraga tim net raksasa",
                "content": """
Bola voli adalah olahraga beregu yang dimainkan oleh dua tim yang masing-masing terdiri dari 6 orang pemain. Kedua tim dipisahkan oleh sebuah net tinggi di tengah lapangan berukuran 18 x 9 meter.

**Aturan & Regulasi Utama:**
1. **Sistem Skor:** Menggunakan sistem *Rally Point* hingga 25 poin pada setiap setnya. Tim dinyatakan menang jika mengamankan 3 set terlebih dahulu.
2. **Sentuhan Bola:** Setiap tim hanya diperbolehkan memukul atau menyentuh bola maksimal 3 kali berturut-turut sebelum bola harus diseberangkan ke area lawan.
3. **Rotasi:** Pemain harus melakukan rotasi posisi (berputar searah jarum jam) setiap kali timnya berhasil merebut hak servis dari lawan.

**Teknik Dasar:** *Service* (atas/bawah), *passing* (atas/bawah untuk mengumpan), *spike/smash* (pukulan keras menukik), dan *blocking* (membendung serangan di depan net).
"""
            },
            "bola basket": {
                "emoji": "🏀",
                "desc": "Olahraga ketangkasan ring",
                "content": """
Bola basket adalah olahraga bola besar yang dimainkan oleh dua tim berlawanan dengan masing-masing beranggotakan 5 orang pemain aktif di dalam lapangan.

**Aturan & Regulasi Utama:**
1. **Durasi:** Berdasarkan standar FIBA, pertandingan dibagi menjadi 4 babak (kuarter) dengan durasi masing-masing 10 menit (4 x 10 menit).
2. **Sistem Poin:** Tembakan di dalam garis penalti bernilai 2 poin, tembakan dari luar garis penalti bernilai 3 poin, dan tembakan bebas (*free throw*) bernilai 1 poin.
3. **Pergerakan Bola:** Pemain dilarang membawa bola tanpa memantulkannya (*traveling*) atau memantulkan bola kembali setelah sempat memegangnya dengan kedua tangan (*double dribble*).

**Teknik Dasar:** *Dribbling* (menggiring), *passing* (chest pass/bounce pass/overhead pass), *shooting* (menembak), dan *rebound* (menangkap bola pantul).
"""
            },
            "tenis meja": {
                "emoji": "🏓",
                "desc": "Olahraga bola kecil cepat",
                "content": """
Tenis meja, atau yang sering disebut pingpong, adalah cabang olahraga raket yang dimainkan oleh dua orang (tunggal) atau dua pasang (ganda) yang berhadapan menggunakan bola seluloid ringan dan bet kayu berlapis karet di atas meja khusus.

**Aturan & Regulasi Utama:**
1. **Sistem Skor:** Satu set permainan dimenangkan oleh pemain yang terlebih dahulu mencapai skor 11 poin. Jika terjadi skor imbang 10-10, permainan dilanjutkan hingga salah satu pihak unggul 2 poin (*deuce*).
2. **Aturan Servis:** Bola harus dilambungkan minimal 16 cm dari telapak tangan sebelum dipukul, dan harus memantul sekali di meja sendiri baru kemudian melewati net ke meja lawan.

**Teknik Dasar:** Pegangan bet (*shakehand grip* atau *penhold grip*), sikap siap sedia (*stance*), pukulan *forehand*, dan pukulan *backhand*.
"""
            },
            "karapan sapi": {
                "emoji": "🐂",
                "desc": "Olahraga balap tradisional Madura",
                "content": """
Karapan Sapi adalah olahraga balap tradisional yang khas dan berasal dari Pulau Madura, Jawa Timur. Olahraga ini memadukan ketangkasan, budaya, dan perawatan hewan ternak.

**Sistem Permainan:**
1. **Mekanisme:** Sepasang sapi jantan dipasangkan pada sejenis kereta kayu tempat berdiri seorang joki. Joki tersebut mengendalikan arah dan kecepatan lari sapi di atas trek tanah sepanjang sekitar 100 hingga 130 meter.
2. **Penilaian:** Pasangan sapi yang berhasil mencapai garis finis dengan catatan waktu tercepat dan lurus tanpa keluar jalur dinyatakan sebagai pemenang.
3. **Nilai Budaya:** Selain menjadi ajang adu kecepatan, olahraga ini menjadi lambang status sosial dan pesta rakyat setelah masa panen selesai.
"""
            },
            "batik": {
                "emoji": "🎨",
                "desc": "Warisan budaya kain malam",
                "content": """
Batik adalah teknik menghias kain menggunakan bahan malam (lilin khusus) untuk membentuk pola dekoratif estetis. 

Indonesia memiliki kekayaan corak motif batik legendaris seperti motif Parang, Kawung, Mega Mendung, dan Sidomukti yang masing-masing memiliki makna filosofis tersendiri.
"""
            },
            "angklung": {
                "emoji": "🎵",
                "desc": "Alat musik bambu Jawa Barat",
                "content": """
Angklung adalah alat musik tradisional berlaras diatonis atau pentatonis yang terbuat dari pipa-pipa bambu. 

Alat musik asli masyarakat Sunda di Jawa Barat ini dimainkan dengan cara digoyangkan hingga menghasilkan benturan bunyi nada yang harmonis.
"""
            },
            "tari saman": {
                "emoji": "💃",
                "desc": "Tari tradisional dari Aceh",
                "content": """
Tari Saman berasal dari dataran tinggi Gayo, Provinsi Aceh. Tarian ini sangat terkenal di kancah internasional karena menonjolkan kombinasi gerakan tepuk tangan dan dada yang cepat, kompak, serta harmonis antar penarinya.
"""
            },
            "reog ponorogo": {
                "emoji": "🦁",
                "desc": "Seni tradisional Jawa Timur",
                "content": """
Reog Ponorogo adalah kesenian tradisional yang berasal dari Jawa Timur. Ciri utamanya adalah topeng kepala singa besar yang dihiasi bulu-bulu merak raksasa (singa barong) yang ditarikan dengan kekuatan gigi dan otot leher sang penari.
"""
            },
            "wayang kulit": {
                "emoji": "🎭",
                "desc": "Seni pertunjukan bayangan",
                "content": """
Wayang Kulit adalah seni pertunjukan tradisional Jawa yang menggunakan narasi bayangan dari boneka kulit kerbau. Pertunjukan ini dipimpin oleh seorang Dalang dan diiringi alunan musik gamelan yang membawakan kisah epik seperti Ramayana atau Mahabharata.
"""
            },
            "egrang": {
                "emoji": "🪜",
                "desc": "Olahraga tradisional bambu",
                "content": """
Egrang adalah permainan sekaligus olahraga tradisional Indonesia yang menggunakan dua bilah bambu panjang. Pemain harus berdiri di atas pijakan kaki bambu tersebut dan berjalan menjaga keseimbangan agar tidak terjatuh ke tanah.
"""
            },
            "lari karung": {
                "emoji": "🦘",
                "desc": "Olahraga ketangkasan rakyat",
                "content": """
Lari karung atau balap karung adalah olahraga tradisional rakyat yang sering dilombakan saat perayaan kemerdekaan. Pemain memasukkan bagian bawah tubuhnya ke dalam karung goni lalu berlomba mencapai garis finis dengan cara melompat-lompat.
"""
            }
        }

        # Pola Regular Expression Dinamis
        self.pattern = "|".join(
            map(re.escape, self.knowledge.keys())
        )

    def detect_topic(self, text):
        text = text.lower()
        match = re.search(self.pattern, text)
        if match:
            return match.group(0)
        return None