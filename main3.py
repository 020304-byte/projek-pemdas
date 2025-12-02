import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import time

# --- Konfigurasi ---
LOGO_PATH = "logo herday.png" 
ILLUSTRATION_PATH = "wanita haid.png" 
CALENDAR_ICON_PATH = "logo herday.png" # Ganti dengan path logo kalender kecil jika berbeda!

BACKGROUND_COLOR = "#F4C2C2"  # Warna latar belakang pink muda
BAR_COLOR = "#A00B32"         # Warna bar pink/maroon
TEXT_COLOR = "#A00B32"         # Warna teks HerDay
BUTTON_COLOR = "#F4C2C2"      # Warna tombol Continue with email

# Global variable to store email entry reference for access across functions
email_entry_ref = None

# --- Navigasi ---
# Fungsi untuk kembali ke halaman sebelumnya (ke Halaman Awal)
def kembali_ke_halaman_awal():
    tampilkan_halaman_awal()

# --- Fungsi Aksi Registrasi ---
def aksi_lanjut_email():
    """Aksi saat menekan tombol Next di halaman 'Enter your email'."""
    global email_entry_ref
    
    if email_entry_ref:
        email = email_entry_ref.get().strip()
        if "@" in email and "." in email:
            messagebox.showinfo("Sukses", f"Email '{email}' tercatat. Lanjut ke verifikasi/password.")
            # Di sini Anda akan memanggil fungsi untuk Halaman Verifikasi atau Password
        else:
            messagebox.showerror("Error", "Masukkan format email yang valid.")
    else:
        messagebox.showerror("Error", "Error: Entry email tidak ditemukan.")


# --- Halaman Registrasi 2: Input Email ---
def tampilkan_input_email():
    """Menampilkan halaman input email."""
    global email_entry_ref
    
    for widget in root.winfo_children():
        widget.destroy()

    root.title("HerDay - Masukkan Email")

    # --- Header (Tombol Kembali) ---
    btn_back = tk.Button(
        root, 
        text="←", # Teks panah kembali
        command=kembali_ke_halaman_awal, # Kembali ke halaman awal registrasi/login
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
        highlightbackground=BACKGROUND_COLOR, # Border saat tidak fokus
        highlightcolor=BAR_COLOR,            # Border saat fokus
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
    
    for widget in root.winfo_children():
        widget.destroy()

    root.title("HerDay - Registrasi")

    # --- Header (Tombol Kembali) ---
    btn_back = tk.Button(
        root, 
        text="←", # Teks panah kembali
        command=kembali_ke_halaman_awal, # Kembali ke halaman awal (Let's Start/Restore)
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
        # *Pastikan file calendar_icon.png tersedia!*
        cal_image = Image.open(CALENDAR_ICON_PATH)
        cal_image = cal_image.resize((100, 100), Image.Resampling.LANCZOS)
        cal = ImageTk.PhotoImage(cal_image)
        
        label_cal = tk.Label(content_frame, image=cal, bg="white")
        label_cal.image_ref = cal # Simpan referensi
        label_cal.pack(pady=20)
        
    except FileNotFoundError:
        tk.Label(
            content_frame, 
            text="[Logo Kalender Kecil]", 
            font=("Inter", 14), 
            bg="white", 
            fg=BAR_COLOR
        ).pack(pady=20)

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
        command=tampilkan_input_email, # Panggil halaman input email
        font=("Inter", 14, "bold"),
        bg=BUTTON_COLOR,       # Warna pink muda
        fg=BAR_COLOR,          # Warna teks pink gelap
        relief="flat",             
        height=3,                  
        bd=0
    )
    btn_email.pack(pady=50, padx=20, fill="x") 

    # 4. Already have an account? Enter
    tk.Label(
        content_frame, 
        text="Already have an account?", 
        font=("Inter", 10), 
        bg="white", 
        fg=BAR_COLOR
    ).pack(pady=(50, 0))

    btn_enter = tk.Button(
        content_frame, 
        text="Enter", 
        command=aksi_pulihkan_data, # Bisa langsung panggil fungsi pemulihan/login
        font=("Inter", 12, "bold"),
        bg="white",
        fg=BAR_COLOR,
        relief="flat",
        bd=0
    )
    btn_enter.pack() 


# --- Halaman Awal (Onboarding) ---
def aksi_mulai_baru():
    """Diubah: langsung ke Halaman Registrasi 1."""
    tampilkan_registrasi_email()

def aksi_pulihkan_data():
    """Aksi saat pengguna memilih 'Restore my data'."""
    messagebox.showinfo("Proses", "Membuka proses pemulihan data/login...")

def tampilkan_halaman_awal():
    """Menampilkan halaman Awal (New Member vs. Restore Data)."""
    # ... (Isi fungsi ini sama persis dengan yang ada di jawaban sebelumnya) ...
    
    root.deiconify() 
    root.title("HerDay - Halaman Awal")
    root.geometry("400x600")
    root.config(bg="white")
    
    for widget in root.winfo_children():
        widget.destroy()

    content_frame = tk.Frame(root, bg="white")
    content_frame.pack(pady=30, padx=20, fill="both", expand=True)
    
    # Gambar Ilustrasi
    try:
        ILLUSTRATION_PATH = "assets/wanita haid.png"
        illus_image = Image.open(ILLUSTRATION_PATH)
        illus_image = illus_image.resize((350, 350), Image.Resampling.LANCZOS)
        illus = ImageTk.PhotoImage(illus_image)
        label_illus = tk.Label(content_frame, image=illus, bg="white")
        label_illus.image_ref = illus
        label_illus.pack(pady=20)
    except FileNotFoundError:
        tk.Label(content_frame, text="wanita haid.png", font=("Inter", 14), bg="white", fg="#888888").pack(pady=20)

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


# --- Fungsi Splash Screen dan Progress Bar (Tidak Berubah) ---

# --- Fungsi untuk Animasi Progress Bar ---
def update_progress(splash, canvas, bar_item, current_width, target_width, max_width, delay, step):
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
        splash.destroy()
        # Setelah splash, langsung ke Halaman Awal
        tampilkan_halaman_awal() 

# --- Fungsi untuk Menampilkan Splash Screen ---
def tampilkan_splash():
    root.withdraw() 
    splash = tk.Toplevel(root)
    splash.title("HerDay Loading")
    WINDOW_WIDTH = 500 
    WINDOW_HEIGHT = 500
    splash.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    splash.config(bg=BACKGROUND_COLOR)
    splash.overrideredirect(True) 
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x_c = int((screen_width / 2) - (WINDOW_WIDTH / 2))
    y_c = int((screen_height / 2) - (WINDOW_HEIGHT / 2))
    splash.geometry(f"+{x_c}+{y_c}")
    canvas = tk.Canvas(splash, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=BACKGROUND_COLOR, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    try:
        logo_image = Image.open(LOGO_PATH) 
        logo_image = logo_image.resize((150, 150), Image.Resampling.LANCZOS)
        logo = ImageTk.PhotoImage(logo_image)
        canvas.create_image(WINDOW_WIDTH/2, 170, image=logo, anchor="center")
        splash.logo_ref = logo 
    except FileNotFoundError:
        canvas.create_text(
            WINDOW_WIDTH/2, 170, 
            text="[Logo Kalender]", 
            fill=TEXT_COLOR, 
            font=("Inter", 16, "bold")
        )

    canvas.create_text(
        WINDOW_WIDTH/2, 270, 
        text="HerDay", 
        fill=TEXT_COLOR, 
        font=("Inter", 20, "bold")
    )
    
    MAX_BAR_LENGTH = 200 
    
    canvas.create_rectangle(
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 415,  
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2 + MAX_BAR_LENGTH, 425, 
        fill="white", outline="white"
    )
    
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
        splash, 
        canvas, 
        initial_bar, 
        0, 
        MAX_BAR_LENGTH, 
        WINDOW_WIDTH, 
        FRAME_RATE_MS, 
        STEP_SIZE 
    )
    
    splash.mainloop()

# --- Program Utama ---
root = tk.Tk()
root.config(bg="white") 
root.geometry("800x600") 

tampilkan_splash()

root.mainloop()