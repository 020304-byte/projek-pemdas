import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk 
from functools import partial
import os
import random

# Path Dasar
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class DashboardApp(ctk.CTk):
    # --- Quotes untuk Setiap Mood (Dipotong) ---
    MOOD_QUOTES = {
        "Angry": ["Ambil napas dalam-dalam. Kemarahanmu valid, tapi jangan biarkan ia mengendalikan harimu. Kamu lebih kuat dari emosimu.", "Marah itu manusiawi. Tuliskan tiga hal yang kamu syukuri saat ini. Fokus pada kebaikan."],
        "Sad": ["Jangan sedih ya, kamu sudah keren banget hari ini! Istirahatlah sejenak, besok kita mulai lagi.", "Perasaan sedih itu valid. Ingat, setelah hujan selalu ada pelangi. Tetap semangat, kamu tidak sendirian."],
        "Happy": ["Senyummu menular! Mari jaga energi positif ini sepanjang hari. Bagus sekali, kamu luar biasa!", "Nikmati kebahagiaan ini! Rayakan kemenangan kecil hari ini."],
        "Worried": ["Kekhawatiran adalah bayangan, bukan kenyataan. Fokus pada apa yang bisa kamu kendalikan. Kamu pasti bisa melalui ini.", "Tuliskan semua yang kamu khawatirkan, lalu buang kertasnya. Bebanmu akan terasa lebih ringan. Kamu hebat!"],
        "Bored": ["Waktunya bergerak! Coba pose yoga baru atau minum air. Sedikit perubahan bisa menyalakan semangatmu lagi.", "Kebosanan adalah panggilan untuk petualangan baru. Apa satu hal kecil yang bisa kamu lakukan sekarang untuk dirimu?"]
    }
    
    def _init_(self):
        super()._init_()
        self.title("Home Dashboard")
        self.geometry("850x650")
        
        self.grid_rowconfigure(0, weight=0); self.grid_rowconfigure(1, weight=1); self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=1)

        self.BG_PINK = '#fce4ec'; self.PRIMARY_PINK = '#880e4f'; self.SECONDARY_PINK = '#D81B60'
        self.configure(fg_color=self.BG_PINK)
        
        self.username = "Poppy more"; self.cycle_day = 1; self.cycle_length = 23
        self.water_glasses = [False] * 8 
        self.DINO_TEXT = "🦖"; self.star_icon_text = "⭐"
        self.mood_buttons_ref = {}
        
        self.dino_icon = None
        self.load_icons()

        self.setup_header()
        self.setup_content()
        self.setup_footer()

    def load_icons(self):
        try:
             dino_path = os.path.join(BASE_DIR, "assets", "luna_icon.png")
             pil_dino = Image.open(dino_path).resize((60, 60), Image.LANCZOS)
             self.dino_icon = ctk.CTkImage(light_image=pil_dino, size=(60, 60))
        except Exception:
             self.dino_icon = None
             print("Peringatan: Gagal memuat gambar Dino. Menggunakan emoji.")

    def get_random_quote(self, mood):
        if mood in self.MOOD_QUOTES:
            return random.choice(self.MOOD_QUOTES[mood])
        return "Terima kasih telah berbagi! Ingat, kamu kuat."

    # --- SETUP MOOD TRACKER DENGAN PERBAIKAN BINDING ---
    def setup_mood_tracker(self, parent):
        moods = [("Angry", "😡"), ("Sad", "😢"), ("Happy", "😊"), ("Worried", "😟"), ("Bored", "🥱")]
        mood_frame = ctk.CTkFrame(parent, fg_color="transparent")
        mood_frame.grid(row=4, column=0, sticky="ew", pady=10)
        
        for i, (name, icon) in enumerate(moods):
            mood_frame.grid_columnconfigure(i, weight=1)
            
            btn_frame = ctk.CTkFrame(mood_frame, fg_color="transparent")
            btn_frame.grid(row=0, column=i, padx=5)
            
            # Tombol Ikon Emosi
            button = ctk.CTkButton(btn_frame, text=icon, font=('Arial', 36), text_color='black', 
                                   fg_color='white', hover_color='#F0F0F0', width=50, height=50, corner_radius=25,
                                   border_width=0
                                  )
            
            # --- FIX: Menggunakan lambda untuk binding (menciptakan closure) ---
            button.configure(command=lambda n=name, b=button: self.select_mood(n, b))
            
            button.pack()
            
            # Nama Emosi
            ctk.CTkLabel(btn_frame, text=name, font=('Arial', 10), text_color=self.PRIMARY_PINK).pack()
            
            # Simpan referensi ke tombol
            self.mood_buttons_ref[name] = button

    def select_mood(self, mood_name, selected_button):
        # 1. Reset styling semua tombol mood
        for btn in self.mood_buttons_ref.values():
            btn.configure(border_width=0)
            
        # 2. Sorot mood yang dipilih
        selected_button.configure(border_width=3, border_color=self.SECONDARY_PINK)
        
        # 3. Menampilkan Quotes Acak
        quote = random.choice(self.MOOD_QUOTES.get(mood_name, ["Terima kasih telah berbagi! Ingat, kamu kuat."]))
        messagebox.showinfo(f"Mood: {mood_name}", quote)

    # --- Setup Content, Header, Footer dan fungsi lainnya (Sama seperti sebelumnya) ---

    def setup_header(self):
        header_frame = ctk.CTkFrame(self, fg_color=self.BG_PINK, height=50, corner_radius=0)
        header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=10)
        header_frame.grid_columnconfigure(1, weight=1)

        ctk.CTkButton(header_frame, text="☰", font=('Arial', 24), text_color=self.PRIMARY_PINK, 
                      fg_color="transparent", hover_color=self.BG_PINK, width=40,
                      command=lambda: messagebox.showinfo("Menu", "Menu Samping dibuka!")
                      ).grid(row=0, column=0, sticky="w")
        
        ctk.CTkButton(header_frame, text="🔔", font=('Arial', 24), text_color=self.PRIMARY_PINK, 
                      fg_color="transparent", hover_color=self.BG_PINK, width=40,
                      command=lambda: messagebox.showinfo("Notifikasi", "Notifikasi dibuka!")
                      ).grid(row=0, column=2, sticky="e")

    def setup_content(self):
        content_frame = ctk.CTkFrame(self, fg_color=self.BG_PINK)
        content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        content_frame.grid_columnconfigure((0, 1), weight=1)

        left_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        left_frame.grid(row=0, column=0, sticky="nwe", padx=10, pady=5)
        left_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(left_frame, text=f"Hi, {self.username}", font=('Arial', 18, 'bold'), text_color=self.SECONDARY_PINK
                     ).grid(row=0, column=0, sticky="w", pady=(0, 10))

        cycle_box = ctk.CTkFrame(left_frame, fg_color="white", corner_radius=15, border_color=self.SECONDARY_PINK, border_width=2)
        cycle_box.grid(row=1, column=0, sticky="ew", pady=10)
        cycle_box.grid_columnconfigure((0, 1), weight=1)

        cycle_text_frame = ctk.CTkFrame(cycle_box, fg_color="transparent")
        cycle_text_frame.grid(row=0, column=0, sticky="nsw", padx=15, pady=15)
        
        ctk.CTkLabel(cycle_text_frame, text="Period:", font=('Arial', 18, 'bold'), text_color=self.PRIMARY_PINK
                     ).pack(anchor="w")
        ctk.CTkLabel(cycle_text_frame, text=f"Day {self.cycle_day}", font=('Arial', 32, 'bold'), text_color=self.SECONDARY_PINK
                                      ).pack(anchor="w")
        ctk.CTkLabel(cycle_text_frame, text=f"Cycle lasted {self.cycle_length} days", font=('Arial', 12), text_color='gray'
                     ).pack(anchor="w")

        ctk.CTkButton(cycle_box, text="Edit period test", fg_color=self.SECONDARY_PINK, hover_color=self.PRIMARY_PINK, 
                      command=lambda: messagebox.showinfo("Edit", "Edit Siklus dibuka!")
                      ).grid(row=1, column=0, columnspan=2, padx=15, pady=(0, 15), sticky="ew")

        if self.dino_icon:
            ctk.CTkLabel(cycle_box, image=self.dino_icon, text=""
                         ).grid(row=0, column=1, sticky="se", padx=15, pady=15)
        else:
            ctk.CTkLabel(cycle_box, text=self.DINO_TEXT, font=('Arial', 40), fg_color="transparent"
                         ).grid(row=0, column=1, sticky="se", padx=15, pady=15)


        ctk.CTkLabel(left_frame, text="How are you feeling today?", font=('Arial', 18, 'bold'), text_color=self.PRIMARY_PINK
                     ).grid(row=2, column=0, sticky="w", pady=(20, 5))
        ctk.CTkLabel(left_frame, text="!! Select one", font=('Arial', 12), text_color='red'
                     ).grid(row=3, column=0, sticky="w")
        
        self.setup_mood_tracker(left_frame)

        right_frame = ctk.CTkFrame(content_frame, fg_color="white", corner_radius=15, border_color=self.SECONDARY_PINK, border_width=2)
        right_frame.grid(row=0, column=1, sticky="nwes", padx=10, pady=5, rowspan=2)
        right_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

        ctk.CTkLabel(right_frame, text="Drink your water!", font=('Arial', 20, 'bold'), text_color=self.SECONDARY_PINK
                     ).grid(row=0, column=0, columnspan=4, pady=15)

        self.setup_water_tracker(right_frame)
        
        ctk.CTkLabel(right_frame, text="*Berikan bintang setiap kali kamu telah minum segelas air", font=('Arial', 8, 'italic'), text_color='gray'
                     ).grid(row=9, column=0, columnspan=4, pady=(10, 5))

    def setup_water_tracker(self, parent):
        glass_size = 70
        
        for i in range(8):
            row = (i // 4) + 1 
            col = i % 4
            
            glass_frame = ctk.CTkFrame(parent, fg_color="transparent", width=glass_size, height=glass_size)
            glass_frame.grid(row=row, column=col, padx=5, pady=5, sticky="n")
            glass_frame.grid_columnconfigure(0, weight=1)
            
            ctk.CTkLabel(glass_frame, text="🥛", font=('Arial', 40), text_color='skyblue', fg_color="transparent").grid(row=0, column=0)
            ctk.CTkLabel(glass_frame, text="250ml", font=('Arial', 10), text_color='gray').grid(row=1, column=0)
            
            star_label = ctk.CTkLabel(glass_frame, text=self.star_icon_text, font=('Arial', 20), text_color='gold', fg_color="transparent")
            star_label.place(relx=0.5, rely=0.3, anchor="center")
            star_label.lower() 
            
            ctk.CTkButton(glass_frame, text="", fg_color='transparent', hover_color='#00000010', width=glass_size, height=glass_size,
                          command=partial(self.toggle_water_star, i, star_label)
                          ).place(relx=0.5, rely=0.5, anchor="center")

    def toggle_water_star(self, index, star_label):
        if not self.water_glasses[index]:
            star_label.lift() 
            self.water_glasses[index] = True
        else:
            star_label.lower() 
            self.water_glasses[index] = False
        

    def setup_footer(self):
        footer_frame = ctk.CTkFrame(self, fg_color="white", height=60, corner_radius=0)
        footer_frame.grid(row=2, column=0, sticky="ew")
        footer_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        nav_items = [
            ("🏠", "Home", 1),      
            ("🗓", "Calendar", 0), 
            ("♡", "Love", 0),       
            ("💬", "Chat", 0)            
        ]
        
        for i, (icon_char, name, is_active) in enumerate(nav_items):
            color = self.SECONDARY_PINK if is_active else 'gray'
            weight = 'bold' if is_active else 'normal'
            
            def create_command(name):
                return lambda: messagebox.showinfo("Navigasi", f"Menuju halaman {name}!")
            
            nav_button = ctk.CTkButton(
                footer_frame, 
                text=icon_char, 
                font=('Arial', 30, weight), 
                text_color=color, 
                fg_color="transparent",
                hover_color=self.BG_PINK, 
                command=create_command(name),
                width=50
            ) 
            nav_button.grid(row=0, column=i, sticky="nsew", padx=5, pady=5)


if __name__ == "_main_":
    app = DashboardApp()
    app.mainloop()