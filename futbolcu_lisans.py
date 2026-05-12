import tkinter as tk
from tkinter import messagebox, ttk

class Bilet:
    def __init__(self, ad, takim, tribun, fiyat):
        self.ad = ad
        self.takim = takim
        self.tribun = tribun
        self.fiyat = fiyat

class MacSistemi:
    def __init__(self):
        self.toplam_kapasite = 47834 
        self.deplasman_kontenjani = 2392 
        self.ev_sahibi_satislar = []
        self.deplasman_satislar = []
        
        self.ev_fiyatlari = {
            "VIP / Loca": 15000, "1907 Tribünü": 12000,
            "Fenerium Alt": 5000, "Maraton Alt": 4500, "Kale Arkası (Ev)": 900
        }
        self.dep_fiyatlari = {"Misafir Tribünü (Deplasman)": 900}

    def bilet_kes(self, bilet_nesnesi):
        if bilet_nesnesi.takim == "Beşiktaş":
            if len(self.deplasman_satislar) < self.deplasman_kontenjani:
                self.deplasman_satislar.append(bilet_nesnesi)
                return True
        else:
            if len(self.ev_sahibi_satislar) < (self.toplam_kapasite - self.deplasman_kontenjani):
                self.ev_sahibi_satislar.append(bilet_nesnesi)
                return True
        return False

class DerbiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Match Day Pro - Ülker Stadyumu Yönetimi")
        self.root.geometry("1100x850")
        self.root.configure(bg="#12372a") 

        self.sistem = MacSistemi()
        self.arayuz_kur()

    def arayuz_kur(self):
        header = tk.Frame(self.root, bg="#436850", height=150)
        header.pack(fill="x")
        
        tk.Label(header, text="FENERBAHÇE - BEŞİKTAŞ", font=("Impact", 22), bg="#436850", fg="#fbfada").pack(pady=(10, 2))
        
        self.lbl_logo = tk.Label(header, bg="#436850")
        self.lbl_logo.pack()
        try:
            full_img = tk.PhotoImage(file="fbbjk.png")
            self.logo_img = full_img.subsample(8, 8) 
            self.lbl_logo.config(image=self.logo_img)
        except:
            self.lbl_logo.config(text="[ LOGO ]", fg="#a8e063")

        info_frame = tk.Frame(self.root, bg="#12372a")
        info_frame.pack(fill="x", pady=5)
        
        self.lbl_ev_kap = tk.Label(info_frame, text=f"FB Kontenjan: {self.sistem.toplam_kapasite - self.sistem.deplasman_kontenjani}", bg="#12372a", fg="white", font=("Arial", 10, "bold"))
        self.lbl_ev_kap.pack(side="left", padx=50)
        
        self.lbl_dep_kap = tk.Label(info_frame, text=f"BJK Kontenjan: {self.sistem.deplasman_kontenjani}", bg="#12372a", fg="white", font=("Arial", 10, "bold"))
        self.lbl_dep_kap.pack(side="right", padx=50)

        main_body = tk.Frame(self.root, bg="#12372a")
        main_body.pack(fill="both", expand=False, padx=20, pady=5)

        left_panel = tk.Frame(main_body, bg="#12372a")
        left_panel.pack(side="left", fill="y", padx=10)

        form = tk.LabelFrame(left_panel, text=" BİLET KAYDI ", bg="#12372a", fg="#fbfada", font=("Segoe UI", 9, "bold"), padx=10, pady=10)
        form.pack(fill="x")

        tk.Label(form, text="Ad Soyad:", bg="#12372a", fg="white").grid(row=0, column=0, sticky="w", pady=5)
        self.ent_ad = tk.Entry(form, width=20)
        self.ent_ad.grid(row=0, column=1, padx=5)

        tk.Label(form, text="Takım:", bg="#12372a", fg="white").grid(row=1, column=0, sticky="w", pady=5)
        self.takim_var = tk.StringVar(value="Fenerbahçe")
        tk.Radiobutton(form, text="FB", variable=self.takim_var, value="Fenerbahçe", command=self.kategori_guncelle, bg="#12372a", fg="white", selectcolor="#436850").grid(row=1, column=1, sticky="w")
        tk.Radiobutton(form, text="BJK", variable=self.takim_var, value="Beşiktaş", command=self.kategori_guncelle, bg="#12372a", fg="white", selectcolor="#436850").grid(row=1, column=1, sticky="e")

        self.combo_tribun = ttk.Combobox(form, width=18, state="readonly")
        self.combo_tribun.grid(row=2, column=1, pady=5)
        self.combo_tribun.bind("<<ComboboxSelected>>", self.fiyat_guncelle)

        self.lbl_fiyat = tk.Label(form, text="ÜCRET: ---", font=("Segoe UI", 10, "bold"), bg="#12372a", fg="#fbfada")
        self.lbl_fiyat.grid(row=3, column=0, columnspan=2, pady=5)

        tk.Button(left_panel, text="BİLETİ ONAYLA", command=self.satis_yap, bg="#fbfada", fg="#12372a", font=("Segoe UI", 10, "bold"), width=20, bd=0).pack(pady=5)

        right_panel = tk.LabelFrame(main_body, text=" STADYUM PLANI ", bg="#1b263b", fg="white", padx=5, pady=5)
        right_panel.pack(side="right", fill="both", expand=True, padx=10)

        self.img_label = tk.Label(right_panel, bg="#1b263b")
        self.img_label.pack(fill="both", expand=True)
        try:
            self.stad_resmi = tk.PhotoImage(file="plan.png")
            self.img_label.config(image=self.stad_resmi)
        except:
            self.img_label.config(text="[ plan.png ]", fg="#778da9")

        self.tree = ttk.Treeview(self.root, columns=("Ad", "Takim", "Tribun", "Fiyat"), show="headings", height=6)
        for col in ("Ad", "Takim", "Tribun", "Fiyat"): 
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=150, anchor="center")
        self.tree.pack(fill="x", padx=30, pady=(5, 20))

        self.kategori_guncelle()

    def kategori_guncelle(self):
        kats = list(self.sistem.dep_fiyatlari.keys()) if self.takim_var.get() == "Beşiktaş" else list(self.sistem.ev_fiyatlari.keys())
        self.combo_tribun['values'] = kats
        self.combo_tribun.current(0)
        self.fiyat_guncelle(None)

    def fiyat_guncelle(self, event):
        liste = self.sistem.dep_fiyatlari if self.takim_var.get() == "Beşiktaş" else self.sistem.ev_fiyatlari
        self.lbl_fiyat.config(text=f"ÜCRET: {liste[self.combo_tribun.get()]} TL")

    def satis_yap(self):
        ad = self.ent_ad.get()
        if ad:
            takim = self.takim_var.get()
            liste = self.sistem.dep_fiyatlari if takim == "Beşiktaş" else self.sistem.ev_fiyatlari
            bilet = Bilet(ad, takim, self.combo_tribun.get(), liste[self.combo_tribun.get()])
            
            if self.sistem.bilet_kes(bilet):
                self.tree.insert("", "end", values=(ad, bilet.takim, bilet.tribun, f"{bilet.fiyat} TL"))
                self.ent_ad.delete(0, tk.END)
                fb_kalan = (self.sistem.toplam_kapasite - self.sistem.deplasman_kontenjani) - len(self.sistem.ev_sahibi_satislar)
                bjk_kalan = self.sistem.deplasman_kontenjani - len(self.sistem.deplasman_satislar)
                self.lbl_ev_kap.config(text=f"FB Kontenjan: {fb_kalan}")
                self.lbl_dep_kap.config(text=f"BJK Kontenjan: {bjk_kalan}")
                messagebox.showinfo("Başarılı", "Bilet kesildi.")
            else:
                messagebox.showwarning("Kapasite", "İlgili tribün için kontenjan dolmuştur!")
        else: messagebox.showerror("Hata", "Ad girin!")

if __name__ == "__main__":
    root = tk.Tk()
    app = DerbiApp(root)
    root.mainloop()