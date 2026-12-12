import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

def kaynak_yolu(goreceli_yol):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, goreceli_yol)

class NetPulseKurulum(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("NetPulse Pro - Kurulum Sihirbazı")
        self.geometry("480x340")
        self.resizable(False, False)
        self.configure(bg="#0f172a")

        self.kurulum_dizini = tk.StringVar(value=os.path.join(os.environ["LOCALAPPDATA"], "NetPulsePro"))
        self.masaustu_kisayol = tk.BooleanVar(value=True)
        self.kurulum_sonu_ac = tk.BooleanVar(value=True)

        # Başlık
        tk.Label(self, text="📡 NetPulse Pro Kurulumu", font=("Segoe UI", 16, "bold"), bg="#0f172a", fg="#38bdf8").pack(pady=(20, 5))
        tk.Label(self, text="Canlı İnternet Hızı & Ping Monitörü Kurulum Sihirbazı", font=("Segoe UI", 9), bg="#0f172a", fg="#94a3b8").pack(pady=(0, 20))

        # Klasör Seçimi
        frame_dir = tk.Frame(self, bg="#0f172a")
        frame_dir.pack(fill="x", padx=30, pady=5)
        tk.Label(frame_dir, text="Kurulum Klasörü:", font=("Segoe UI", 10), bg="#0f172a", fg="white").pack(anchor="w")
        
        entry_frame = tk.Frame(frame_dir, bg="#0f172a")
        entry_frame.pack(fill="x", pady=5)
        tk.Entry(entry_frame, textvariable=self.kurulum_dizini, width=42, bg="#1e293b", fg="white", relief="flat").pack(side="left", ipady=5)
        tk.Button(entry_frame, text="Gözat...", command=self.klasor_sec, bg="#334155", fg="white", relief="flat", cursor="hand2").pack(side="right", padx=(5, 0), ipady=3)

        # Seçenekler
        tk.Checkbutton(self, text="Masaüstüne kısayol oluştur", variable=self.masaustu_kisayol, bg="#0f172a", fg="white", selectcolor="#1e293b", activebackground="#0f172a", activeforeground="white").pack(anchor="w", padx=30, pady=(12, 2))
        tk.Checkbutton(self, text="Kurulum bitince NetPulse Pro'yu başlat", variable=self.kurulum_sonu_ac, bg="#0f172a", fg="white", selectcolor="#1e293b", activebackground="#0f172a", activeforeground="white").pack(anchor="w", padx=30, pady=2)

        # Kur Butonu
        tk.Button(self, text="Kurulumu Başlat", command=self.kurulumu_yap, font=("Segoe UI", 11, "bold"), bg="#0284c7", fg="white", relief="flat", width=22, height=2, cursor="hand2").pack(pady=20)

    def klasor_sec(self):
        secilen = filedialog.askdirectory()
        if secilen:
            self.kurulum_dizini.set(os.path.join(secilen, "NetPulsePro"))

    def kisayol_olustur(self, hedef_exe, hedef_klasor):
        masaustu = os.path.join(os.path.expanduser("~"), "Desktop")
        kisayol_yolu = os.path.join(masaustu, "NetPulse Pro.lnk")
        ps_komutu = (
            f'$s=(New-Object -COM WScript.Shell).CreateShortcut("{kisayol_yolu}");'
            f'$s.TargetPath="{hedef_exe}";'
            f'$s.WorkingDirectory="{hedef_klasor}";'
            f'$s.IconLocation="{hedef_exe},0";'
            f'$s.Save()'
        )
        subprocess.run(["powershell", "-NoProfile", "-Command", ps_komutu], creationflags=subprocess.CREATE_NO_WINDOW, check=True)

    def kurulumu_yap(self):
        hedef_klasor = self.kurulum_dizini.get()
        try:
            os.makedirs(hedef_klasor, exist_ok=True)
            
            kaynak_exe = kaynak_yolu("netpulse.exe")
            hedef_exe = os.path.join(hedef_klasor, "netpulse.exe")
            shutil.copy2(kaynak_exe, hedef_exe)

            if self.masaustu_kisayol.get():
                self.kisayol_olustur(hedef_exe, hedef_klasor)

            messagebox.showinfo("Başarılı", "NetPulse Pro bilgisayarınıza başarıyla kuruldu!")
            
            if self.kurulum_sonu_ac.get():
                subprocess.Popen([hedef_exe], cwd=hedef_klasor)
                
            self.destroy()
        except Exception as e:
            messagebox.showerror("Hata", f"Kurulum sırasında bir hata oluştu:\n{e}")

if __name__ == "__main__":
    app = NetPulseKurulum()
    app.mainloop()
