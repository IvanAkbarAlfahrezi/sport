from enum import Enum, auto
from nlp_engine import NLPEngine
import random

class State(Enum):
    GREETING = auto()
    DISCUSSION = auto()

class EduFSM:

    def __init__(self):
        self.state = State.GREETING
        self.nlp = NLPEngine()
        self.response = ""

    def get_response(self):
        return self.response

    def step(self, user_input=""):
        # Bersihkan input user agar deteksi lebih akurat
        user_input_clean = user_input.lower().strip()
        intent = self.nlp.detect_topic(user_input_clean)

        # ========================================================
        # STATE 1: GREETING (Sapaan Awal Otomatis Sistem)
        # ========================================================
        if self.state == State.GREETING:
            self.response = """
Halo 👋

Selamat datang di **Ruang Santai Nusantara 🌿**

Aku bisa membantu kamu belajar tentang:
🏸 Olahraga Indonesia
🎭 Budaya Nusantara
🎶 Musik Tradisional
💃 Tari Daerah

Silakan tanyakan topik yang ingin kamu pelajari.
"""
            self.state = State.DISCUSSION

        # ========================================================
        # STATE 2: DISCUSSION (Proses Tanya Jawab & Komunikasi Interaktif)
        # ========================================================
        elif self.state == State.DISCUSSION:
            
            # Kumpulan kata sapaan (Hello / Sapaan santai)
            hello_keywords = ["halo", "hai", "hello", "hey", "hi",  "p", "spada"]
            
            # Kumpulan kata terima kasih
            thanks_keywords = ["terima kasih", "makasih", "thanks", "thank you", "thx", "suwun", "oke", "siap"]

            # 1. JIKA USER SAY HELLO / MENYAPA
            if any(word == user_input_clean or user_input_clean.startswith(word + " ") for word in hello_keywords):
                hello_responses = [
                    "Halo juga! Ada yang bisa aku bantu seputar kebudayaan atau olahraga Indonesia? 😊",
                    "Hai! Senang kamu menyapa lagi. Mau bahas atau cari tahu tentang topik apa kali ini? 🌿",
                    "Halo! Aku siap membantu. Ketik saja kata kunci budaya atau olahraga yang ingin kamu pelajari ya! ✨"
                ]
                self.response = random.choice(hello_responses)
            
            # 2. JIKA USER SAY THANKS / TERIMA KASIH
            elif any(word in user_input_clean for word in thanks_keywords):
                thanks_responses = [
                    "Sama-sama! Senang bisa berbagi pengetahuan tentang Nusantara denganmu. Kalau ada topik lain yang ingin kamu kepoin, langsung ketik aja ya! 😊",
                    "Sama-sama! Semoga informasinya bermanfaat ya. Sistem FSM-ku masih stand-by di sini kalau kamu mau nanya topik lainnya. 👍",
                    "Kembali kasih! Senang bisa membantu. Ketik kata kunci budaya atau olahraga lain kalau kamu masih penasaran! ✨"
                ]
                self.response = random.choice(thanks_responses)
            
            # 3. JIKA MATCH DENGAN KEYWORD DI NLP ENGINE (Materi Budaya/Olahraga)
            elif intent:
                data = self.nlp.knowledge[intent]
                self.response = f"""
### {data['emoji']} {intent.title()}

{data['content']}
"""
            
            # 4. JIKA INPUT TIDAK DIKENALI OLEH SEMUA KONDISI DI ATAS
            else:
                self.response = """
Maaf, aku belum memahami topik atau instruksi tersebut. 🥺

Biar mesin otomata (FSM) ini bisa merespons, coba masukkan pertanyaan yang mengandung kata kunci seperti:
- **Pencak Silat** atau **Sepak Bola**
- **Batik** atau **Angklung**
- **Tari Saman** atau **Bulu Tangkis**

Silakan ketik kembali topik yang ingin kamu pelajari!
"""