import socket
import threading
import time
import customtkinter as ctk
import psutil

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class NetPulseApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("NetPulse Pro")
        self.geometry("360x260")
        self.resizable(False, False)

        self.ustte_tut = ctk.BooleanVar(value=True)
        self.attributes("-topmost", True)  # Pencereyi her zaman üstte tutar

        self.son_alinan = psutil.net_io_counters().bytes_recv
        self.son_gonderilen = psutil.net_io_counters().bytes_sent
        self.ping_ms = "Ölçülüyor..."

        # Başlık
        ctk.CTkLabel(self, text="📡 NetPulse Pro", font=("Segoe UI", 20, "bold")).pack(pady=(15, 2))
        ctk.CTkLabel(self, text="Canlı İnternet Hızı & Ping Monitörü", font=("Segoe UI", 11), text_color="gray").pack(pady=(0, 12))

        # Hız Kartı
        self.card = ctk.CTkFrame(self)
        self.card.pack(padx=25, pady=5, fill="x")

        self.lbl_down = ctk.CTkLabel(self.card, text="⬇️ İndirme: 0.0 KB/s", font=("Segoe UI", 14, "bold"), text_color="#38bdf8")
        self.lbl_down.pack(pady=(10, 4))

        self.lbl_up = ctk.CTkLabel(self.card, text="⬆️ Yükleme: 0.0 KB/s", font=("Segoe UI", 14, "bold"), text_color="#4ade80")
        self.lbl_up.pack(pady=4)

        self.lbl_ping = ctk.CTkLabel(self.card, text="⚡ Ping: Hesaplanıyor...", font=("Segoe UI", 13, "bold"), text_color="#facc15")
        self.lbl_ping.pack(pady=(4, 10))

        # Her Zaman Üstte Seçeneği
        self.chk_top = ctk.CTkCheckbutton(self, text="Pencereyi her zaman en üstte tut", variable=self.ustte_tut, command=self.topmost_degistir, font=("Segoe UI", 12))
        self.chk_top.pack(pady=15)

        threading.Thread(target=self.ping_olc, daemon=True).start()
        self.hiz_guncelle()

    def topmost_degistir(self):
        self.attributes("-topmost", self.ustte_tut.get())

    def boyut_formatla(self, bayt):
        if bayt < 1024:
            return f"{bayt:.1f} B/s"
        elif bayt < 1024 ** 2:
            return f"{bayt / 1024:.1f} KB/s"
        else:
            return f"{bayt / (1024 ** 2):.2f} MB/s"

    def hiz_guncelle(self):
        mevcut = psutil.net_io_counters()
        indirilen_fark = mevcut.bytes_recv - self.son_alinan
        gonderilen_fark = mevcut.bytes_sent - self.son_gonderilen

        self.son_alinan = mevcut.bytes_recv
        self.son_gonderilen = mevcut.bytes_sent

        self.lbl_down.configure(text=f"⬇️ İndirme: {self.boyut_formatla(indirilen_fark)}")
        self.lbl_up.configure(text=f"⬆️ Yükleme: {self.boyut_formatla(gonderilen_fark)}")
        self.lbl_ping.configure(text=f"⚡ Ping: {self.ping_ms}")

        self.after(1000, self.hiz_guncelle)

    def ping_olc(self):
        while True:
            try:
                baslangic = time.time()
                soket = socket.create_connection(("8.8.8.8", 53), timeout=2)
                soket.close()
                gecikme = int((time.time() - baslangic) * 1000)
                self.ping_ms = f"{gecikme} ms"
            except Exception:
                self.ping_ms = "Bağlantı Yok"
            time.sleep(2)

if __name__ == "__main__":
    app = NetPulseApp()
    app.mainloop()
