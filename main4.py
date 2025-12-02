import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import time
from datetime import datetime, timedelta

# --- KONFIGURASI DAN PATH ---
LOGO_PATH = "logo herday.png" 
ILLUSTRATION_PATH = "assets/wanita haid.png" 
CALENDAR_ICON_PATH = "logo herday.png" 
LOGIN_SUCCESS_IMAGE_PATH = "1000336913.png" 
HOMEPAGE_ILLUSTRATION_PATH = "assets/dino_poppy.png" # Asumsi Anda memiliki gambar dinosaurus

# Warna-warna
BACKGROUND_COLOR = "#F4C2C2"  # Pink muda Registrasi/Splash
BAR_COLOR = "#A00B32"         # Merah Marun (Teks & Checkmark)
TEXT_COLOR = "#A00B32"         
BUTTON_COLOR = "#F4C2C2"      
HOMEPAGE_BG = "#FDF0F3"       # Warna latar belakang Homepage (putih/pink sangat muda)
WATER_CONTAINER_COLOR = "#FFFFFF" # Warna kotak background Water Tracker
WATER_GLASS_COLOR = "#90D5FF" # Warna air


# Global variable untuk menyimpan Entry widget agar bisa diakses
email_entry_ref = None

# --- VARIABEL DATA INPUT SIKLUS & AKUN ---
periode_length_entry = None 
cycle_length_entry = None  
period_start_entry = None   

# Variabel global baru untuk referensi Entry
username_entry_ref = None
password_entry_ref = None
login_username_entry_ref = None 
login_password_entry_ref = None 

# Variabel untuk manajemen input tanggal (StringVar)
date_var = None

# 🌟 DATA PENGGUNA GLOBAL (PENTING UNTUK HOMEPAGE)
USER_DATA = {
    "username": "Pengguna", # Default
    "periode_length": 5,    # Default (hari menstruasi)
    "cycle_length": 28,     # Default (panjang siklus total)
    "last_period_date": datetime.now() - timedelta(days=30), # Simpan sebagai datetime
    "water_count": 0,       # Pelacak minum
}
# ----------------------------------------------------------------------
#                         FUNGSI TRACE DAN NAVIGASI
# ----------------------------------------------------------------------

def trace_date_input(*args):
    """
    Fungsi Callback yang secara otomatis memformat input tanggal menjadi dd/mm/yyyy.
    """
    global date_var
    
    current_text = date_var.get()
    
    digits_only = ''.join(filter(str.isdigit, current_text))
    
    formatted_text = ''
    
    if len(digits_only) > 8:
        digits_only = digits_only[:8]
        
    for i, char in enumerate(digits_only):
        if i == 2 or i == 4: 
            formatted_text += '/'
        formatted_text += char
        
    if formatted_text != current_text:
        if hasattr(date_var, '_trace_id'):
            date_var.trace_remove('write', date_var._trace_id)
        
        if len(formatted_text) > 10:
            formatted_text = formatted_text[:10]
            
        date_var.set(formatted_text)
        
        date_var._trace_id = date_var.trace_add('write', trace_date_input)


# --- Navigasi ---
def clear_window():
    """Membersihkan semua widget dari jendela utama (root)."""
    for widget in root.winfo_children():
        widget.destroy()

# Navigasi ke homepage
def go_to_homepage():
    tampilkan_homepage()

def kembali_ke_halaman_awal():
    """Kembali dari halaman registrasi ke halaman Let's Start/Restore."""
    tampilkan_halaman_awal()

def kembali_ke_input_email():
    """Kembali dari halaman Buat Akun ke halaman Input Email."""
    tampilkan_input_email()

def kembali_ke_buat_akun():
    """Kembali dari Input Siklus 1/3 ke halaman Buat Akun."""
    tampilkan_buat_akun()

def kembali_ke_siklus_1():
    """Kembali dari Input Siklus 2/3 ke halaman Input Siklus 1/3."""
    tampilkan_input_siklus_1()

def kembali_ke_siklus_2():
    """Kembali dari Input Siklus 3/3 ke halaman Input Siklus 2/3."""
    tampilkan_input_siklus_2()

# --- Aksi Input Siklus ---

def aksi_siklus_1():
    """Aksi Next di 1/3 (Berapa lama menstruasi)."""
    global periode_length_entry
    
    try:
        days = int(periode_length_entry.get().strip())
        if 1 <= days <= 15: 
            # SIMPAN DATA SIKLUS: periode_length
            USER_DATA["periode_length"] = days
            tampilkan_input_siklus_2() 
        else:
            messagebox.showerror("Error", "Masukkan jumlah hari yang valid (1-15 hari).")
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka saja.")

def aksi_siklus_2():
    """Aksi Next di 2/3 (Berapa lama siklus)."""
    global cycle_length_entry
    
    try:
        days = int(cycle_length_entry.get().strip())
        if 21 <= days <= 35: 
            # SIMPAN DATA SIKLUS: cycle_length
            USER_DATA["cycle_length"] = days
            tampilkan_input_siklus_3() 
        else:
            messagebox.showerror("Error", "Masukkan panjang siklus yang valid (biasanya 21-35 hari).")
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka saja.")

def aksi_siklus_3():
    """Aksi Next di 3/3 (Tanggal mulai periode terakhir)."""
    global period_start_entry
    date_str = period_start_entry.get().strip()
    
    try:
        # Validasi format dd/mm/yyyy
        date_obj = datetime.strptime(date_str, '%d/%m/%Y')
        # SIMPAN DATA SIKLUS: last_period_date
        USER_DATA["last_period_date"] = date_obj
        
        tampilkan_halaman_sukses() 
    except ValueError:
        messagebox.showerror("Error", "Format tanggal tidak valid. Pastikan format DD/MM/YYYY dan tanggalnya valid.")


# --- Aksi Registrasi/Login ---

def aksi_buat_akun():
    """
    Aksi saat menekan tombol Next di halaman Buat Akun.
    Melakukan validasi password minimal 6 karakter dan menyimpan username.
    """
    global username_entry_ref, password_entry_ref
    
    username = username_entry_ref.get().strip()
    password = password_entry_ref.get() 
    
    if not username:
        messagebox.showerror("Error", "Username tidak boleh kosong.")
        return
        
    if len(password) < 6:
        messagebox.showerror("Error", "Password harus memiliki minimal 6 karakter.")
        return
    
    # SIMPAN DATA AKUN: username
    USER_DATA["username"] = username
    
    # Setelah validasi sukses, lanjut ke input siklus pertama (1/3)
    tampilkan_input_siklus_1() 

def aksi_login_restore():
    """Aksi saat menekan tombol Login/Restore di halaman Login/Restore."""
    global login_username_entry_ref, login_password_entry_ref
    
    username_input = login_username_entry_ref.get().strip()
    password_input = login_password_entry_ref.get()
    
    # --- Simulasi Otentikasi Hardcoded ---
    VALID_USERNAME = "userherday"
    VALID_PASSWORD = "password123"
    
    if username_input == VALID_USERNAME and password_input == VALID_PASSWORD:
        # SIMULASI: Jika login sukses, set username dari input
        USER_DATA["username"] = username_input
        # SIMULASI: Berikan data siklus default (atau data yang disimpan)
        USER_DATA["periode_length"] = 5
        USER_DATA["cycle_length"] = 28
        USER_DATA["last_period_date"] = datetime.now() - timedelta(days=20)
        
        tampilkan_halaman_sukses_login()
    else:
        # Simulasi gagal
        messagebox.showerror("Login Gagal", "Username atau Password salah. Silakan coba lagi.")


def aksi_pulihkan_data():
    """Aksi saat pengguna memilih 'Restore my data'. Sekarang menampilkan halaman login."""
    tampilkan_login_restore() 

def aksi_lanjut_email():
    """Aksi saat menekan tombol Next di halaman 'Enter your email'."""
    global email_entry_ref
    
    if email_entry_ref:
        email = email_entry_ref.get().strip()
        if "@" in email and "." in email and len(email) > 5:
            tampilkan_buat_akun() 
        else:
            messagebox.showerror("Error", "Masukkan format email yang valid.")
    else:
        messagebox.showerror("Error", "Error: Entry email tidak ditemukan.")

def aksi_mulai_baru():
    """Aksi saat menekan 'Let's start'. Langsung ke Halaman Registrasi 1."""
    tampilkan_registrasi_email()


# ----------------------------------------------------------------------
#                         FUNGSI LOGIKA SIKLUS (BARU)
# ----------------------------------------------------------------------
def hitung_dan_tampilkan_siklus():
    """
    Menghitung status siklus (Period: Day X atau Period Coming: H-X days).
    """
    
    last_date = USER_DATA["last_period_date"].replace(hour=0, minute=0, second=0, microsecond=0)
    cycle_len = USER_DATA["cycle_length"]
    period_len = USER_DATA["periode_length"]
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    # Hitung Kapan Periode Berikutnya Diharapkan (Expected Next Period)
    next_expected_period = last_date + timedelta(days=cycle_len)
    
    # Hitung Jarak Hari dari Periode Terakhir
    days_since_last_period = (today - last_date).days
    
    # --- LOGIKA TAMPILAN SIKLUS ---
    
    if 0 <= days_since_last_period < period_len:
        # 1. SEDANG HAID (PERIOD: Day X)
        period_day = days_since_last_period + 1
        status_text = f"Period:\nDay {period_day}"
        cycle_info = f"Cycle lasted {days_since_last_period} days"
    
    elif days_since_last_period < cycle_len:
        # 2. PERIODE AKAN DATANG (PERIOD COMING)
        days_until_next_period = (next_expected_period - today).days
        status_text = "Period Coming:"
        cycle_info = f"H-{days_until_next_period} days"
    
    else:
        # 3. TERLAMBAT/IRREGULAR (atau hari pertama siklus baru)
        status_text = "Period Due"
        cycle_info = f"Late by {days_since_last_period - cycle_len} days"
    
    return status_text, cycle_info


# ----------------------------------------------------------------------
#                         TAMPILAN HOMEPAGE (BARU)
# ----------------------------------------------------------------------
def tampilkan_homepage():
    """Menampilkan halaman utama (Homepage) aplikasi HerDay."""
    clear_window()
    root.title("HerDay - Homepage")
    root.config(bg=HOMEPAGE_BG)

    # Variabel untuk melacak status gelas
    water_glasses_state = [tk.IntVar(value=0) for _ in range(8)]
    
    # Fungsi untuk mengubah status gelas
    def toggle_water_glass(index):
        if water_glasses_state[index].get() == 0:
            water_glasses_state[index].set(1)
            USER_DATA["water_count"] += 1
        else:
            # Opsional: memungkinkan user un-check
            water_glasses_state[index].set(0)
            USER_DATA["water_count"] -= 1

    # --- BAR ATAS ---
    top_bar = tk.Frame(root, bg=HOMEPAGE_BG)
    top_bar.pack(fill="x", padx=15, pady=(20, 10))

    # Menu (Hamburger Icon)
    tk.Label(top_bar, text="≡", font=("Inter", 24), fg=BAR_COLOR, bg=HOMEPAGE_BG).pack(side="left")

    # Notification Bell
    tk.Label(top_bar, text="🔔", font=("Inter", 20), fg=BAR_COLOR, bg=HOMEPAGE_BG).pack(side="right")

    # --- KONTEN UTAMA ---
    content_frame = tk.Frame(root, bg=HOMEPAGE_BG)
    content_frame.pack(fill="both", expand=True, padx=15, pady=5)

    # 1. BAGIAN KIRI: SIKLUS & MOOD
    left_frame = tk.Frame(content_frame, bg=HOMEPAGE_BG)
    left_frame.pack(side="left", fill="y", expand=True)

    # Header & Illustration
    username = USER_DATA["username"]
    tk.Label(left_frame, text=f"Hi, {username}", font=("Inter", 16, "bold"), fg=TEXT_COLOR, bg=HOMEPAGE_BG).pack(anchor="w", pady=(0, 10))

    # Siklus Status
    status_text, cycle_info = hitung_dan_tampilkan_siklus()
    
    tk.Label(left_frame, text=status_text, font=("Inter", 24, "bold"), fg=BAR_COLOR, bg=HOMEPAGE_BG).pack(anchor="w")
    tk.Label(left_frame, text=cycle_info, font=("Inter", 14), fg=TEXT_COLOR, bg=HOMEPAGE_BG).pack(anchor="w")
    
    tk.Button(left_frame, text="Edit period test", font=("Inter", 10), fg=BAR_COLOR, bg=HOMEPAGE_BG, bd=0, relief="flat", underline=0).pack(anchor="w", pady=(5, 20))
    
    # Dinosaurus (Placeholder Image)
    # Karena tidak ada path yang disediakan, saya menggunakan Label placeholder.
    try:
        dino_img = Image.open(HOMEPAGE_ILLUSTRATION_PATH) 
        dino_img = dino_img.resize((100, 100), Image.Resampling.LANCZOS)
        dino_photo = ImageTk.PhotoImage(dino_img)
        dino_label = tk.Label(left_frame, image=dino_photo, bg=HOMEPAGE_BG)
        dino_label.image_ref = dino_photo
        dino_label.pack(anchor="w", pady=(0, 20))
    except FileNotFoundError:
         tk.Label(left_frame, text="🦖 Dino Placeholder", font=("Inter", 14), fg=TEXT_COLOR, bg=HOMEPAGE_BG).pack(anchor="w", pady=(0, 20))

    # Mood Tracker (Placeholder)
    tk.Label(left_frame, text="How are you feeling today?", font=("Inter", 16, "bold"), fg=BAR_COLOR, bg=HOMEPAGE_BG).pack(anchor="w", pady=(10, 5))
    tk.Label(left_frame, text="!!Select one", font=("Inter", 10), fg=BAR_COLOR, bg=HOMEPAGE_BG).pack(anchor="w", pady=(0, 10))

    mood_frame = tk.Frame(left_frame, bg=HOMEPAGE_BG)
    mood_frame.pack(anchor="w", pady=(0, 20))
    
    moods = ["😠\nAngry", "😢\nSad", "😊\nHappy", "😟\nWorried", "😒\nBored"]
    for mood in moods:
        tk.Label(mood_frame, text=mood, font=("Inter", 12), bg=HOMEPAGE_BG, padx=5).pack(side="left")


    # 2. BAGIAN KANAN: WATER TRACKER
    right_frame = tk.Frame(content_frame, bg=HOMEPAGE_BG)
    right_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))

    tk.Label(right_frame, text="Drink your water!", font=("Inter", 16, "bold"), fg=TEXT_COLOR, bg=HOMEPAGE_BG).pack(anchor="w", pady=(0, 10))

    water_container = tk.Frame(right_frame, bg=WATER_CONTAINER_COLOR, padx=10, pady=10, bd=1, relief="solid")
    water_container.pack(fill="x")

    def create_water_glass(parent_frame, glass_index, is_top_row):
        # Buat Frame untuk satu gelas
        glass_frame = tk.Frame(parent_frame, bg=WATER_CONTAINER_COLOR)
        
        # Canvas untuk menggambar gelas dan bintang
        canvas_glass = tk.Canvas(glass_frame, width=60, height=80, bg=WATER_CONTAINER_COLOR, highlightthickness=0)
        
        # Gambar Gelas (persegi panjang dengan lengkungan atas/bawah)
        canvas_glass.create_rectangle(10, 10, 50, 70, outline=WATER_GLASS_COLOR, width=2)
        
        # Isi Air (simulasi)
        canvas_glass.create_rectangle(11, 40, 49, 69, fill=WATER_GLASS_COLOR, outline="")

        # Label Volume
        tk.Label(glass_frame, text="250ml", font=("Inter", 8), bg=WATER_CONTAINER_COLOR, fg="#888888").pack()
        
        # Logika Tanda Bintang
        def draw_star(event):
            toggle_water_glass(glass_index)
            canvas_glass.delete("star") # Hapus bintang lama

            if water_glasses_state[glass_index].get() == 1:
                # Koordinat Bintang (di tengah air)
                cx, cy = 30, 55
                size = 10
                
                points = [
                    cx, cy - size, 
                    cx + size // 4, cy + size // 4, 
                    cx + size, cy + size // 4, 
                    cx + size // 4, cy + size // 2, 
                    cx + size // 2, cy + size, 
                    cx, cy + size // 2, 
                    cx - size // 2, cy + size, 
                    cx - size // 4, cy + size // 2, 
                    cx - size, cy + size // 4, 
                    cx - size // 4, cy + size // 4
                ]
                
                # Menggambar bintang kuning
                canvas_glass.create_polygon(points, fill="#FFD700", outline="#FFA500", tags="star")
            
            # Update teks (tidak ditampilkan di gambar, tapi bisa ditambahkan di sini)
            # tk.Label(right_frame, text=f"Total: {USER_DATA['water_count']}/8", bg=HOMEPAGE_BG).place(x=0, y=0)


        # Bind klik pada Canvas
        canvas_glass.bind("<Button-1>", draw_star)
        canvas_glass.pack()
        
        return glass_frame

    # Row 1
    row1 = tk.Frame(water_container, bg=WATER_CONTAINER_COLOR)
    row1.pack(pady=5)
    for i in range(4):
        glass_frame = create_water_glass(row1, i, True)
        glass_frame.pack(side="left", padx=5)

    # Row 2
    row2 = tk.Frame(water_container, bg=WATER_CONTAINER_COLOR)
    row2.pack(pady=5)
    for i in range(4):
        glass_frame = create_water_glass(row2, i + 4, False)
        glass_frame.pack(side="left", padx=5)

    tk.Label(water_container, text="*Berikan bintang setiap kali kamu minum segelas air", font=("Inter", 8, "italic"), fg="#888888", bg=WATER_CONTAINER_COLOR).pack(pady=(10, 0))


    # --- BOTTOM BAR (Placeholder) ---
    bottom_bar = tk.Frame(root, bg="#FFFFFF", bd=1, relief="solid")
    bottom_bar.pack(side="bottom", fill="x")
    
    nav_icons = ["🏠", "📅", "❤", "💬"]
    for icon in nav_icons:
        tk.Label(bottom_bar, text=icon, font=("Inter", 24), fg=BAR_COLOR, bg="#FFFFFF", padx=20, pady=5).pack(side="left", expand=True)

# ----------------------------------------------------------------------
#                         TAMPILAN HALAMAN APLIKASI
# ----------------------------------------------------------------------

## 🟢 FUNGSI SUKSES LOGIN (Navigasi ke Homepage)
def tampilkan_halaman_sukses_login():
    """Menampilkan halaman 'Login successful' dengan ikon bulat."""
    clear_window()
    root.title("HerDay - Login Sukses")
    
    LOGIN_BACKGROUND_COLOR = "#F7C3C9" 
    root.config(bg=LOGIN_BACKGROUND_COLOR) 
    
    content_frame = tk.Frame(root, bg=LOGIN_BACKGROUND_COLOR)
    content_frame.pack(expand=True)

    # --- KODE UNTUK MEMBUAT IKON BULAT (Checkmark) ---
    try:
        CHECKMARK_COLOR = BAR_COLOR # #A00B32 
        
        canvas_check = tk.Canvas(content_frame, width=120, height=120, bg=LOGIN_BACKGROUND_COLOR, highlightthickness=0)
        
        canvas_check.create_oval(10, 10, 110, 110, fill="white", outline="white")
        
        canvas_check.create_line(35, 60, 55, 80, fill=CHECKMARK_COLOR, width=8, capstyle=tk.ROUND) 
        canvas_check.create_line(55, 80, 85, 40, fill=CHECKMARK_COLOR, width=8, capstyle=tk.ROUND) 
        canvas_check.pack(pady=50)

    except Exception:
        tk.Label(content_frame, text="✓", font=("Inter", 60, "bold"), bg="white", fg=BAR_COLOR).pack(pady=50)
    
    # Teks Sukses
    tk.Label(
        content_frame, 
        text="Login successful", 
        font=("Inter", 16, "bold"), 
        bg=LOGIN_BACKGROUND_COLOR, 
        fg="white"
    ).pack(pady=20)
    
    # Navigasi otomatis setelah 1 detik
    root.after(1000, tampilkan_homepage)


## 🔄 FUNGSI SUKSES REGISTRASI (Navigasi ke Homepage)
def tampilkan_halaman_sukses():
    """Menampilkan halaman 'You have successfully created an account' dengan ikon bulat mulus."""
    clear_window()
    root.title("HerDay - Akun Sukses")
    root.config(bg=BACKGROUND_COLOR) 
    
    content_frame = tk.Frame(root, bg=BACKGROUND_COLOR)
    content_frame.pack(expand=True)
    
    # --- KODE UNTUK MEMBUAT IKON BULAT (Checkmark) ---
    try:
        CHECKMARK_COLOR = BAR_COLOR # #A00B32 

        # Ikon Checklist
        canvas_check = tk.Canvas(content_frame, width=120, height=120, bg=BACKGROUND_COLOR, highlightthickness=0)
        canvas_check.create_oval(10, 10, 110, 110, fill="white", outline="white")
        
        canvas_check.create_line(35, 60, 55, 80, fill=CHECKMARK_COLOR, width=8, capstyle=tk.ROUND) 
        canvas_check.create_line(55, 80, 85, 40, fill=CHECKMARK_COLOR, width=8, capstyle=tk.ROUND) 
        canvas_check.pack(pady=50)

    except Exception:
        tk.Label(content_frame, text="✓", font=("Inter", 60, "bold"), bg="white", fg=BAR_COLOR).pack(pady=20)
    
    # Teks Sukses
    tk.Label(
        content_frame, 
        text="You have successfully\ncreated an account", 
        font=("Inter", 16, "bold"), 
        bg=BACKGROUND_COLOR, 
        fg="white"
    ).pack(pady=20)
    
    # Navigasi otomatis setelah 1 detik
    root.after(1000, tampilkan_homepage)


# --- Halaman Input Siklus 3/3 ---
def tampilkan_input_siklus_3():
    """Menampilkan halaman 3/3: Tanggal mulai periode terakhir."""
    global period_start_entry, date_var 
    clear_window()
    root.title("HerDay - Input Siklus 3/3")

    # Tombol Kembali
    btn_back = tk.Button(root, text="←", command=kembali_ke_siklus_2, font=("Inter", 20), bg="white", fg=BAR_COLOR, relief="flat", bd=0, activebackground="white")
    btn_back.place(x=10, y=10)

    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=100, padx=20, fill="x")

    # Header
    tk.Label(content_frame, text="3/3", font=("Inter", 18, "bold"), bg="white", fg=BAR_COLOR).pack(pady=(20, 10))
    tk.Label(content_frame, text="What's the start date of your period?", font=("Inter", 16, "bold"), bg="white", fg=BAR_COLOR).pack(pady=(0, 30))

    # Kotak Input Tanggal dengan Auto-Format
    date_var = tk.StringVar(root) 
    date_var.set("dd/mm/yyyy") 
    
    # Daftarkan fungsi tracing
    date_var._trace_id = date_var.trace_add('write', trace_date_input) 

    period_start_entry = tk.Entry( 
        content_frame,
        textvariable=date_var, 
        font=("Inter", 18),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR, highlightcolor=BAR_COLOR, highlightthickness=2,
        bg="white", fg="black", justify="center"
    )
    # Ubah binding placeholder agar menggunakan StringVar
    period_start_entry.bind("<FocusIn>", lambda event: date_var.set('') if date_var.get() == "dd/mm/yyyy" else None)
    period_start_entry.bind("<FocusOut>", lambda event: date_var.set("dd/mm/yyyy") if not date_var.get() else None)
    
    period_start_entry.pack(fill="x", ipady=15, padx=20)
    
    # Tombol Next
    btn_next = tk.Button(content_frame, text="Next", command=aksi_siklus_3, font=("Inter", 14, "bold"), bg=BACKGROUND_COLOR, fg=BAR_COLOR, relief="flat", height=2, bd=0)
    btn_next.pack(pady=50, padx=20, fill="x")


# --- Halaman Input Siklus 2/3 ---
def tampilkan_input_siklus_2():
    """Menampilkan halaman 2/3: Berapa lama siklus biasanya berlangsung."""
    global cycle_length_entry
    clear_window()
    root.title("HerDay - Input Siklus 2/3")

    # Tombol Kembali
    btn_back = tk.Button(root, text="←", command=kembali_ke_siklus_1, font=("Inter", 20), bg="white", fg=BAR_COLOR, relief="flat", bd=0, activebackground="white")
    btn_back.place(x=10, y=10)

    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=100, padx=20, fill="x")

    # Header
    tk.Label(content_frame, text="2/3", font=("Inter", 18, "bold"), bg="white", fg=BAR_COLOR).pack(pady=(20, 10))
    tk.Label(content_frame, text="How many days does your cycle usually last?", font=("Inter", 16, "bold"), bg="white", fg=BAR_COLOR).pack(pady=(0, 5))
    tk.Label(content_frame, text="The duration of two period start date, usually 21-35 days", font=("Inter", 10), bg="white", fg="#888888").pack(pady=(0, 30))

    # Kotak Input
    cycle_length_entry = tk.Entry(
        content_frame,
        font=("Inter", 18),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR, highlightcolor=BAR_COLOR, highlightthickness=2,
        bg="white", fg="black", justify="center"
    )
    cycle_length_entry.pack(fill="x", ipady=15, padx=20)
    
    # Tombol Next
    btn_next = tk.Button(content_frame, text="Next", command=aksi_siklus_2, font=("Inter", 14, "bold"), bg=BACKGROUND_COLOR, fg=BAR_COLOR, relief="flat", height=2, bd=0)
    btn_next.pack(pady=50, padx=20, fill="x")


# --- Halaman Input Siklus 1/3 ---
def tampilkan_input_siklus_1():
    """Menampilkan halaman 1/3: Berapa lama menstruasi biasanya berlangsung."""
    global periode_length_entry
    clear_window()
    root.title("HerDay - Input Siklus 1/3")

    # Tombol Kembali
    btn_back = tk.Button(root, text="←", command=kembali_ke_buat_akun, font=("Inter", 20), bg="white", fg=BAR_COLOR, relief="flat", bd=0, activebackground="white")
    btn_back.place(x=10, y=10)

    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=100, padx=20, fill="x")

    # Header
    tk.Label(content_frame, text="1/3", font=("Inter", 18, "bold"), bg="white", fg=BAR_COLOR).pack(pady=(20, 10))
    tk.Label(content_frame, text="How many days does your period usually last?", font=("Inter", 16, "bold"), bg="white", fg=BAR_COLOR).pack(pady=(0, 5))
    tk.Label(content_frame, text="Bleeding usually lasts between 4-7 days", font=("Inter", 10), bg="white", fg="#888888").pack(pady=(0, 30))

    # Kotak Input
    periode_length_entry = tk.Entry(
        content_frame,
        font=("Inter", 18),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR, highlightcolor=BAR_COLOR, highlightthickness=2,
        bg="white", fg="black", justify="center"
    )
    periode_length_entry.pack(fill="x", ipady=15, padx=20)
    
    # Tombol Next
    btn_next = tk.Button(content_frame, text="Next", command=aksi_siklus_1, font=("Inter", 14, "bold"), bg=BACKGROUND_COLOR, fg=BAR_COLOR, relief="flat", height=2, bd=0)
    btn_next.pack(pady=50, padx=20, fill="x")


# --- Halaman Login/Restore ---
def tampilkan_login_restore():
    """Menampilkan halaman Login/Restore (Username dan Password)."""
    global login_username_entry_ref, login_password_entry_ref 
    clear_window()

    root.title("HerDay - Login/Pulihkan")

    # --- Tombol Kembali ---
    btn_back = tk.Button(
        root, 
        text="←", 
        command=kembali_ke_halaman_awal, 
        font=("Inter", 20),
        bg="white",
        fg=BAR_COLOR,
        relief="flat",
        bd=0,
        activebackground="white"
    )
    btn_back.place(x=10, y=10)

    # --- Frame Konten ---
    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=100, padx=20, fill="x")

    # 1. Input Username/Email
    tk.Label(
        content_frame, 
        text="Enter your username/email", 
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(20, 5))
    
    # Simpan referensi Entry
    login_username_entry_ref = tk.Entry(
        content_frame,
        font=("Inter", 14),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR,
        highlightcolor=BAR_COLOR,
        highlightthickness=2,
        bg="white",
        fg="black",
        justify="left"
    )
    login_username_entry_ref.pack(fill="x", ipady=10, padx=20)
    
    # 2. Input Password
    tk.Label(
        content_frame, 
        text="Enter your password", 
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(30, 5))
    
    # Simpan referensi Entry
    login_password_entry_ref = tk.Entry(
        content_frame,
        font=("Inter", 14),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR,
        highlightcolor=BAR_COLOR,
        highlightthickness=2,
        bg="white",
        fg="black",
        justify="left",
        show="*" 
    )
    login_password_entry_ref.pack(fill="x", ipady=10, padx=20)
    
    # 3. Tombol Login/Restore
    btn_next = tk.Button(
        content_frame, 
        text="Login / Restore", 
        command=aksi_login_restore, 
        font=("Inter", 14, "bold"),
        bg=BAR_COLOR,       
        fg="white",             
        relief="flat",             
        height=2,                  
        bd=0
    )
    btn_next.pack(pady=40, padx=20, fill="x")


# --- Halaman Registrasi 3: Buat Username dan Password ---
def tampilkan_buat_akun():
    """Menampilkan halaman Create Username dan Password (Bagian dari alur registrasi)."""
    global username_entry_ref, password_entry_ref 
    
    clear_window()

    root.title("HerDay - Buat Akun")

    # --- Tombol Kembali ---
    btn_back = tk.Button(
        root, 
        text="←", 
        command=kembali_ke_input_email, 
        font=("Inter", 20),
        bg="white",
        fg=BAR_COLOR,
        relief="flat",
        bd=0,
        activebackground="white"
    )
    btn_back.place(x=10, y=10)

    # --- Frame Konten ---
    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=100, padx=20, fill="x")

    # --- 1. Username ---
    tk.Label(
        content_frame, 
        text="Create a username", 
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(20, 5))
    
    # Kotak Input Username
    username_entry_ref = tk.Entry( 
        content_frame,
        font=("Inter", 14),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR,
        highlightcolor=BAR_COLOR,
        highlightthickness=2,
        bg="white",
        fg="black",
        justify="left"
    )
    username_entry_ref.pack(fill="x", ipady=10, padx=20)
    
    # --- 2. Password ---
    tk.Label(
        content_frame, 
        text="Create a password *minimum 6 characters", 
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(30, 5))
    
    # Kotak Input Password
    password_entry_ref = tk.Entry( 
        content_frame,
        font=("Inter", 14),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR,
        highlightcolor=BAR_COLOR,
        highlightthickness=2,
        bg="white",
        fg="black",
        justify="left",
        show="*" 
    )
    password_entry_ref.pack(fill="x", ipady=10, padx=20)
    
    # 3. Tombol Next
    btn_next = tk.Button(
        content_frame, 
        text="Next", 
        command=aksi_buat_akun, 
        font=("Inter", 14, "bold"),
        bg=BACKGROUND_COLOR,       
        fg=BAR_COLOR,             
        relief="flat",             
        height=2,                  
        bd=0
    )
    btn_next.pack(pady=40, padx=20, fill="x")


# --- Halaman Registrasi 2: Input Email ---
def tampilkan_input_email():
    """Menampilkan halaman input email."""
    global email_entry_ref
    clear_window()

    root.title("HerDay - Masukkan Email")

    # --- Tombol Kembali ---
    btn_back = tk.Button(
        root, 
        text="←", 
        command=tampilkan_registrasi_email, 
        font=("Inter", 20),
        bg="white",
        fg=BAR_COLOR,
        relief="flat",
        bd=0,
        activebackground="white"
    )
    btn_back.place(x=10, y=10)

    # --- Frame Konten ---
    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=100, padx=20, fill="x")

    # 1. Label
    tk.Label(
        content_frame, 
        text="Enter your email", 
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=20)
    
    # 2. Kotak Input Email (Entry)
    email_entry_ref = tk.Entry(
        content_frame,
        font=("Inter", 14),
        bd=2,
        relief="solid",
        highlightbackground=BACKGROUND_COLOR,
        highlightcolor=BAR_COLOR,
        highlightthickness=2,
        bg="white",
        fg="black",
        justify="left"
    )
    email_entry_ref.pack(fill="x", ipady=10, padx=20)
    
    # 3. Tombol Next
    btn_next = tk.Button(
        content_frame, 
        text="Next", 
        command=aksi_lanjut_email, 
        font=("Inter", 14, "bold"),
        bg=BACKGROUND_COLOR,       
        fg=BAR_COLOR,             
        relief="flat",             
        height=2,                  
        bd=0
    )
    btn_next.pack(pady=30, padx=20, fill="x")


# --- Halaman Registrasi 1: Pilihan Lanjut dengan Email ---
def tampilkan_registrasi_email():
    """Menampilkan halaman 'Register to start recording your cycle'."""
    clear_window()
    root.title("HerDay - Registrasi")

    # --- Tombol Kembali ---
    btn_back = tk.Button(
        root, 
        text="←", 
        command=kembali_ke_halaman_awal, 
        font=("Inter", 20),
        bg="white",
        fg=BAR_COLOR,
        relief="flat",
        bd=0,
        activebackground="white"
    )
    btn_back.place(x=10, y=10)

    # --- Frame Konten ---
    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=100, padx=20, fill="both", expand=True)
    
    # 1. Ikon Kalender
    try:
        cal_image = Image.open(CALENDAR_ICON_PATH)
        cal_image = cal_image.resize((100, 100), Image.Resampling.LANCZOS)
        cal = ImageTk.PhotoImage(cal_image)
        
        label_cal = tk.Label(content_frame, image=cal, bg="white")
        label_cal.image_ref = cal 
        label_cal.pack(pady=20)
        
    except FileNotFoundError:
        tk.Label(content_frame, text="[Ikon Kalender tidak ditemukan]", font=("Inter", 14), bg="white", fg=BAR_COLOR).pack(pady=20)

    # 2. Teks
    tk.Label(
        content_frame, 
        text="Register to start recording your cycle", 
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=10)
    
    # 3. Tombol Continue with email
    btn_email = tk.Button(
        content_frame, 
        text="Continue with email", 
        command=tampilkan_input_email, 
        font=("Inter", 14, "bold"),
        bg=BUTTON_COLOR,       
        fg=BAR_COLOR,          
        relief="flat",             
        height=3,                  
        bd=0
    )
    btn_email.pack(pady=50, padx=20, fill="x") 

    # 4. Already have an account? Enter
    tk.Label(content_frame, text="Already have an account?", font=("Inter", 10), bg="white", fg=BAR_COLOR).pack(pady=(50, 0))

    btn_enter = tk.Button(
        content_frame, 
        text="Enter", 
        command=aksi_pulihkan_data, 
        font=("Inter", 12, "bold"),
        bg="white",
        fg=BAR_COLOR,
        relief="flat",
        bd=0
    )
    btn_enter.pack() 


# --- Halaman Awal (Onboarding: Let's Start / Restore) ---
def tampilkan_halaman_awal():
    """Menampilkan halaman Awal (New Member vs. Restore Data)."""
    
    root.deiconify() 
    root.title("HerDay - Halaman Awal")
    root.geometry("400x600")
    root.config(bg="white")
    
    clear_window()

    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=30, padx=20, fill="both", expand=True)
    
    # Gambar Ilustrasi (WANITA & KALENDER)
    try:
        illus_image = Image.open(ILLUSTRATION_PATH)
        illus_image = illus_image.resize((250, 250), Image.Resampling.LANCZOS)
        illus = ImageTk.PhotoImage(illus_image)
        label_illus = tk.Label(content_frame, image=illus, bg="white")
        label_illus.image_ref = illus 
        label_illus.pack(pady=20)
    except FileNotFoundError:
        # Jika gambar tidak ditemukan, tampilkan placeholder teks
        tk.Label(content_frame, text="[Ilustrasi Wanita & Kalender tidak ditemukan]", font=("Inter", 14), bg="white", fg="#888888").pack(pady=20)

    # Tombol 1: Let's Start (Pink Muda)
    btn_start = tk.Button(
        content_frame, 
        text="Let's start\nI'm a new member", 
        command=aksi_mulai_baru, 
        font=("Inter", 14, "bold"),
        bg=BACKGROUND_COLOR, 
        fg=BAR_COLOR,
        relief="flat",             
        height=3,                  
        bd=0,
        activebackground=BACKGROUND_COLOR
    )
    btn_start.pack(fill="x", pady=(30, 10), padx=20) 

    # Tombol 2: Restore my data (Pink Gelap)
    btn_restore = tk.Button(
        content_frame, 
        text="Restore my data\nUsed app before", 
        command=aksi_pulihkan_data, 
        font=("Inter", 14, "bold"),
        bg=BAR_COLOR,              
        fg="white",                
        relief="flat",             
        height=3,                  
        bd=0,
        activebackground=BAR_COLOR
    )
    btn_restore.pack(fill="x", pady=10, padx=20) 


# ----------------------------------------------------------------------
#                         SPLASH SCREEN DAN PROGRESS BAR
# ----------------------------------------------------------------------

# --- Fungsi untuk Animasi Progress Bar ---
def update_progress(splash, canvas, bar_item, current_width, target_width, max_width, delay, step):
    """Mengupdate lebar bilah kemajuan secara bertahap."""
    if current_width < target_width:
        new_width = min(current_width + step, target_width)
        canvas.delete(bar_item)
        bar_item = canvas.create_rectangle(
            (max_width - 200) / 2, 415, 
            (max_width - 200) / 2 + new_width, 425, 
            fill=BAR_COLOR, outline=BAR_COLOR
        )
        splash.after(delay, update_progress, splash, canvas, bar_item, new_width, target_width, max_width, delay, step)
    else:
        # Animasi selesai, tutup splash screen dan panggil halaman awal
        splash.after(500, splash.destroy) 
        tampilkan_halaman_awal() 

# --- Fungsi untuk Menampilkan Splash Screen ---
def tampilkan_splash():
    """Membuat dan menampilkan jendela splash screen."""
    
    root.withdraw() 
    
    splash = tk.Toplevel(root)
    splash.title("HerDay Loading")
    WINDOW_WIDTH = 500 
    WINDOW_HEIGHT = 500
    splash.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    splash.config(bg=BACKGROUND_COLOR)
    splash.overrideredirect(True) 
    
    # Posisi tengah layar
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x_c = int((screen_width / 2) - (WINDOW_WIDTH / 2))
    y_c = int((screen_height / 2) - (WINDOW_HEIGHT / 2))
    splash.geometry(f"+{x_c}+{y_c}")
    
    canvas = tk.Canvas(splash, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=BACKGROUND_COLOR, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # Logo
    try:
        logo_image = Image.open(LOGO_PATH) 
        logo_image = logo_image.resize((150, 150), Image.Resampling.LANCZOS)
        logo = ImageTk.PhotoImage(logo_image)
        canvas.create_image(WINDOW_WIDTH/2, 170, image=logo, anchor="center")
        splash.logo_ref = logo 
    except FileNotFoundError:
        canvas.create_text(WINDOW_WIDTH/2, 170, text="[Logo Kalender tidak ditemukan]", fill=TEXT_COLOR, font=("Inter", 16, "bold"))

    # Teks "HerDay"
    canvas.create_text(
        WINDOW_WIDTH/2, 270, 
        text="HerDay", 
        fill=TEXT_COLOR, 
        font=("Inter", 20, "bold")
    )
    
    # Progress Bar Initialization
    MAX_BAR_LENGTH = 200 
    
    # Latar belakang Putih
    canvas.create_rectangle(
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 415,  
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2 + MAX_BAR_LENGTH, 425, 
        fill="white", outline="white"
    )
    
    # Bilah Pink (awal)
    initial_bar = canvas.create_rectangle(
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 415,  
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 425, 
        fill=BAR_COLOR, outline=BAR_COLOR
    )

    DURATION_MS = 3000
    FRAME_RATE_MS = 30 
    TOTAL_FRAMES = DURATION_MS // FRAME_RATE_MS
    STEP_SIZE = MAX_BAR_LENGTH / TOTAL_FRAMES
    
    update_progress(
        splash, canvas, initial_bar, 0, MAX_BAR_LENGTH, WINDOW_WIDTH, FRAME_RATE_MS, STEP_SIZE 
    )
    
    
# ----------------------------------------------------------------------
#                                PROGRAM UTAMA
# ----------------------------------------------------------------------
root = tk.Tk()
root.config(bg="white") 
root.geometry("400x600") 

# Mulai dengan menampilkan splash screen
tampilkan_splash()

# Menjalankan loop utama Tkinter
root.mainloop()