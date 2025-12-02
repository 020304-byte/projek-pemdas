import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import time

# --- KONFIGURASI DAN PATH ---
LOGO_PATH = "HerDay_Logo.png" 
ILLUSTRATION_PATH = "ilustrasi_awal.png" # Path untuk gambar wanita & kalender di Halaman Awal
CALENDAR_ICON_PATH = "calendar_icon.png" # Path untuk ikon kalender kecil di Halaman Registrasi

# Warna-warna
BACKGROUND_COLOR = "#F4C2C2"  # Pink muda (Latar Splash, Tombol Let's Start)
BAR_COLOR = "#A00B32"         # Pink gelap/Maroon (Progress Bar, Tombol Restore, Teks)
TEXT_COLOR = "#A00B32"         # Warna teks HerDay
BUTTON_COLOR = "#F4C2C2"      # Warna tombol Continue with email

# Global variable untuk menyimpan Entry widget agar bisa diakses
email_entry_ref = None

# ----------------------------------------------------------------------
#                         FUNGSI NAVIGASI & AKSI
# ----------------------------------------------------------------------

# --- Navigasi ---
def clear_window():
    """Membersihkan semua widget dari jendela utama (root)."""
    for widget in root.winfo_children():
        widget.destroy()

def kembali_ke_halaman_awal():
    """Kembali dari halaman registrasi ke halaman Let's Start/Restore."""
    tampilkan_halaman_awal()

def kembali_ke_input_email():
    """Kembali dari halaman Buat Akun ke halaman Input Email."""
    tampilkan_input_email()

# --- Aksi Tombol ---

def aksi_buat_akun():
    """Aksi saat menekan tombol Next di halaman Buat Akun (Registrasi)."""
    # Di sini Anda akan menambahkan logika untuk mengambil dan memvalidasi username dan password
    messagebox.showinfo("Akun Dibuat", "Akun berhasil dibuat! Lanjut ke input data siklus.")
    # Selanjutnya: panggil halaman input data siklus

def aksi_login_restore():
    """Aksi saat menekan tombol Login/Restore di halaman Login/Restore."""
    # Di sini Anda akan menambahkan logika otentikasi
    messagebox.showinfo("Login/Restore", "Mengecek kredensial Anda...")
    # Selanjutnya: panggil halaman utama aplikasi setelah login

def aksi_pulihkan_data():
    """Aksi saat pengguna memilih 'Restore my data'. Sekarang menampilkan halaman login."""
    tampilkan_login_restore() # Panggil halaman login/restore

def aksi_lanjut_email():
    """Aksi saat menekan tombol Next di halaman 'Enter your email'."""
    global email_entry_ref
    
    if email_entry_ref:
        email = email_entry_ref.get().strip()
        # Perbaikan validasi email
        if "@" in email and "." in email and len(email) > 5:
            # Sukses: Pindah ke halaman Buat Akun (Registrasi)
            tampilkan_buat_akun() 
        else:
            messagebox.showerror("Error", "Masukkan format email yang valid.")
    else:
        messagebox.showerror("Error", "Error: Entry email tidak ditemukan.")

def aksi_mulai_baru():
    """Aksi saat menekan 'Let's start'. Langsung ke Halaman Registrasi 1."""
    tampilkan_registrasi_email()


# ----------------------------------------------------------------------
#                         TAMPILAN HALAMAN APLIKASI
# ----------------------------------------------------------------------

# --- Halaman Login/Restore (Baru) ---
def tampilkan_login_restore():
    """Menampilkan halaman Login/Restore (Username dan Password)."""
    clear_window()

    root.title("HerDay - Login/Pulihkan")

    # --- Tombol Kembali ---
    btn_back = tk.Button(
        root, 
        text="←", 
        command=kembali_ke_halaman_awal, # Kembali ke Halaman Awal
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
        text="Enter your username/email", # Disesuaikan untuk Login/Restore
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(20, 5))
    
    tk.Entry(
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
    ).pack(fill="x", ipady=10, padx=20)
    
    # 2. Input Password
    tk.Label(
        content_frame, 
        text="Enter your password", # Disesuaikan untuk Login/Restore
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(30, 5))
    
    tk.Entry(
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
    ).pack(fill="x", ipady=10, padx=20)
    
    # 3. Tombol Login/Restore
    btn_next = tk.Button(
        content_frame, 
        text="Login / Restore", 
        command=aksi_login_restore, 
        font=("Inter", 14, "bold"),
        bg=BAR_COLOR,       # Warna Pink Gelap untuk tombol Login/Restore
        fg="white",             
        relief="flat",             
        height=2,                  
        bd=0
    )
    btn_next.pack(pady=40, padx=20, fill="x")


# --- Halaman Registrasi 3: Buat Username dan Password ---
def tampilkan_buat_akun():
    """Menampilkan halaman Create Username dan Password (Bagian dari alur registrasi)."""
    clear_window()

    root.title("HerDay - Buat Akun")

    # --- Tombol Kembali ---
    btn_back = tk.Button(
        root, 
        text="←", 
        command=kembali_ke_input_email, # Kembali ke input email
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
    tk.Entry(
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
    ).pack(fill="x", ipady=10, padx=20)
    
    # --- 2. Password ---
    tk.Label(
        content_frame, 
        text="Create a password *minimum 6 characters", 
        font=("Inter", 16, "bold"), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(30, 5))
    
    # Kotak Input Password
    tk.Entry(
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
        show="*" # Menyembunyikan karakter password
    ).pack(fill="x", ipady=10, padx=20)
    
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
        command=tampilkan_registrasi_email, # Kembali ke Registrasi 1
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
        command=aksi_lanjut_email, # Lanjut ke Buat Akun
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
        command=kembali_ke_halaman_awal, # Kembali ke Halaman Awal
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
        command=tampilkan_input_email, # Lanjut ke halaman input email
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
        command=aksi_mulai_baru, # Lanjut ke Registrasi 1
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
        command=aksi_pulihkan_data, # Lanjut ke Login/Restore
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
        splash.destroy()
        tampilkan_halaman_awal() 

# --- Fungsi untuk Menampilkan Splash Screen ---
def tampilkan_splash():
    """Membuat dan menampilkan jendela splash screen."""
    
    root.withdraw() # Sembunyikan jendela utama
    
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
    
    splash.mainloop()

# ----------------------------------------------------------------------
#                                PROGRAM UTAMA
# ----------------------------------------------------------------------
root = tk.Tk()
root.config(bg="white") 
root.geometry("400x600") # Ukuran default aplikasi

# Mulai dengan menampilkan splash screen
tampilkan_splash()

# Menjalankan loop utama Tkinter
root.mainloop()