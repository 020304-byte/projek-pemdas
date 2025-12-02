import customtkinter as ctk
import calendar
from datetime import date, timedelta

# --- Konfigurasi Visual & Warna ---
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")

# Warna Kustom
PINK_TEXT_HEX = "#FF7094" # Warna pink gelap untuk teks utama/warna penandaan
PINK_BG_HEX = "#FFEAF0"  # Background pink muda (digunakan untuk warna default lingkaran)

class CalendarApp(ctk.CTk):
    def _init_(self):
        super()._init_()
        
        # --- State Aplikasi ---
        self.current_date = date.today()
        # List untuk menyimpan semua tanggal yang ditandai permanen (fleksibel)
        self.selected_dates = [] 
        
        self.title("Aplikasi Kalender Pelacak")
        self.geometry("450x650") 
        self.configure(fg_color=PINK_BG_HEX) 

        # --- Frame Utama Kalender (Konten) ---
        self.main_frame = ctk.CTkFrame(self, fg_color=PINK_BG_HEX)
        self.main_frame.pack(fill="both", expand=True)

        # --- Membangun UI ---
        self.create_header()
        self.create_day_labels()
        self.create_calendar_grid()
        self.create_footer()
        
        self.update_calendar_view()

    # =================================================================
    # 1. HEADER (Menu, Bulan, Navigasi)
    # =================================================================
    def create_header(self):
        header_frame = ctk.CTkFrame(self.main_frame, fg_color=PINK_BG_HEX, height=130)
        header_frame.pack(fill="x", padx=15, pady=(15, 0))
        header_frame.grid_columnconfigure((0, 2), weight=1)
        
        # Baris Menu
        menu_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        menu_frame.grid(row=0, column=0, sticky="w", columnspan=3)
        
        menu_btn = ctk.CTkButton(
            menu_frame, 
            text="≡", width=30, height=30, font=ctk.CTkFont(size=24),
            fg_color="transparent", text_color=PINK_TEXT_HEX,
            hover_color=PINK_BG_HEX, command=self.on_menu_press
        )
        menu_btn.pack(padx=5, pady=5, anchor="w")

        # Baris Bulan dan Navigasi
        month_nav_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        month_nav_frame.grid(row=1, column=0, sticky="ew", columnspan=3, pady=10)
        
        prev_month_btn = ctk.CTkButton(
            month_nav_frame, text="<", width=30, height=30,
            fg_color="transparent", text_color=PINK_TEXT_HEX, hover_color=PINK_BG_HEX,
            command=lambda: self.change_month(-1)
        )
        prev_month_btn.pack(side="left", padx=10)

        self.month_label = ctk.CTkLabel(
            month_nav_frame, text="", font=ctk.CTkFont(size=32, weight="bold"),
            text_color=PINK_TEXT_HEX
        )
        self.month_label.pack(side="left", fill="x", expand=True)

        next_month_btn = ctk.CTkButton(
            month_nav_frame, text=">", width=30, height=30,
            fg_color="transparent", text_color=PINK_TEXT_HEX, hover_color=PINK_BG_HEX,
            command=lambda: self.change_month(1)
        )
        next_month_btn.pack(side="right", padx=10)

    # =================================================================
    # 2. HARI (Mon, Tue, ...)
    # =================================================================
    def create_day_labels(self):
        day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        day_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        day_frame.pack(fill="x", padx=15, pady=(0, 5))
        
        for i in range(7):
            day_frame.grid_columnconfigure(i, weight=1)
            label = ctk.CTkLabel(
                day_frame, text=day_names[i], font=ctk.CTkFont(size=14, weight="bold"),
                text_color=PINK_TEXT_HEX
            )
            label.grid(row=0, column=i, sticky="ew")

    # =================================================================
    # 3. GRID TANGGAL
    # =================================================================
    def create_calendar_grid(self):
        self.calendar_grid_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.calendar_grid_frame.pack(fill="both", expand=True, padx=15)
        
        for i in range(7):
            self.calendar_grid_frame.grid_columnconfigure(i, weight=1)

    # =================================================================
    # 4. FOOTER (Ikon Navigasi Bawah)
    # =================================================================
    def create_footer(self):
        footer_frame = ctk.CTkFrame(self, fg_color="transparent", height=60)
        footer_frame.pack(fill="x", pady=(0, 0)) 
        
        for i in range(4):
            footer_frame.grid_columnconfigure(i, weight=1)
        
        icons = {"🏠": "Home", "🗓": "Calendar", "❤": "Heart", "💬": "Chat"}
        
        col = 0
        for icon_char, icon_name in icons.items():
            
            icon_label = ctk.CTkLabel(
                footer_frame, 
                text=icon_char, width=45, height=45,
                font=ctk.CTkFont(size=28),
                text_color=PINK_TEXT_HEX,
                cursor="hand2"
            )
            icon_label.grid(row=0, column=col, padx=10, pady=5, sticky="n")
            
            # Melampirkan event klik (menggunakan bind untuk CTkLabel)
            icon_label.bind(
                "<Button-1>", 
                lambda event, name=icon_name: self.on_footer_press_label(name)
            )
            
            # Efek hover visual
            icon_label.bind("<Enter>", lambda event, label=icon_label: label.configure(text_color="#FFA0B0"))
            icon_label.bind("<Leave>", lambda event, label=icon_label: label.configure(text_color=PINK_TEXT_HEX))

            col += 1

    # =================================================================
    # 5. LOGIKA KALENDER
    # =================================================================

    def update_calendar_view(self):
        """Menghitung dan memuat tanggal, menerapkan warna penandaan permanen."""
        
        for widget in self.calendar_grid_frame.winfo_children():
            widget.destroy()

        year = self.current_date.year
        month = self.current_date.month
        
        month_name = calendar.month_name[month].upper()
        self.month_label.configure(text=f'{month_name} {year}')

        cal = calendar.monthcalendar(year, month)
        row = 0
        
        for week in cal:
            col = 0
            for day in week:
                if day == 0:
                    btn = ctk.CTkLabel(self.calendar_grid_frame, text="", fg_color="transparent")
                else:
                    date_obj = date(year, month, day)
                    
                    # --- Logika Warna Permanen ---
                    # Cek apakah tanggal ini ada di self.selected_dates
                    is_selected = date_obj in self.selected_dates
                    
                    if is_selected:
                        # Warna penandaan: Foreground (lingkaran) jadi pink gelap
                        btn_fg_color = PINK_TEXT_HEX 
                        btn_text_color = PINK_BG_HEX # Teks jadi pink muda
                        btn_hover_color = PINK_TEXT_HEX
                    else:
                        # Warna default
                        btn_fg_color = PINK_BG_HEX
                        btn_text_color = PINK_TEXT_HEX
                        btn_hover_color = PINK_TEXT_HEX 
                        
                    btn = ctk.CTkButton(
                        self.calendar_grid_frame,
                        text=str(day),
                        width=45, height=45, 
                        corner_radius=45, # Membuatnya terlihat bulat
                        font=ctk.CTkFont(size=14, weight="bold"),
                        
                        # Terapkan warna hasil pengecekan state:
                        fg_color=btn_fg_color, 
                        text_color=btn_text_color,
                        hover_color=btn_hover_color, 
                        
                        command=lambda d=date_obj: self.on_date_press(d)
                    )
                
                btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
                col += 1
            row += 1

    def change_month(self, direction):
        year = self.current_date.year
        month = self.current_date.month
        
        new_month = month + direction
        new_year = year
        
        if new_month > 12:
            new_month = 1
            new_year += 1
        elif new_month < 1:
            new_month = 12
            new_year -= 1
            
        self.current_date = date(new_year, new_month, 1)
        self.update_calendar_view()

    # =================================================================
    # 6. PENANGAN TOMBOL
    # =================================================================

    def on_date_press(self, selected_date):
        """Menandai atau menghapus tanggal secara individual dan fleksibel."""
        
        # Cek apakah tanggal sudah ada di daftar
        if selected_date in self.selected_dates:
            # Jika sudah ada, hapus (Unselect/Clear)
            self.selected_dates.remove(selected_date)
            print(f"Tanggal Dibatalkan: {selected_date}")
        else:
            # Jika belum ada, tambahkan (Select/Mark)
            self.selected_dates.append(selected_date)
            print(f"Tanggal Ditandai: {selected_date}")

        # Muat ulang tampilan untuk menerapkan warna permanen
        self.update_calendar_view() 

    def on_footer_press_label(self, icon_name):
        """Dipanggil saat ikon footer (Label) diklik."""
        print(f"Ikon Footer Ditekan: {icon_name}")
        
    def on_menu_press(self):
        print("Tombol Menu Ditekan")

# --- Jalankan Aplikasi ---
if __name__ == "_main_":
    app = CalendarApp()
    app.mainloop()