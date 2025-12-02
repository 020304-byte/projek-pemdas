# main.py
# PERHATIAN: Pastikan file KV Anda ada di subfolder bernama 'kv_files'
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager
from kivy.properties import NumericProperty
from kivy.clock import Clock
import os

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
# Import tambahan (MDRectangleFlatButton, MDTextField, MDLabel) tidak diperlukan di sini,
# karena semua widget itu di-handle di file KV.

# Memuat file KV dengan path yang tepat
# os.path.dirname(_file_) memastikan path dimulai dari folder tempat main.py berada
Builder.load_file(os.path.join(os.path.dirname(_file_), 'kv_files', 'loading_screen.kv'))
Builder.load_file(os.path.join(os.path.dirname(_file_), 'kv_files', 'login_screen.kv'))


class LoadingScreen(MDScreen):
    """Layar yang menampilkan progress bar saat aplikasi dimuat."""
    progress_value = NumericProperty(0)

    def on_enter(self):
        """Dipanggil setiap kali layar ini ditampilkan."""
        self.progress_value = 0
        self.progress_event = Clock.schedule_interval(self.update_progress, 0.1)

    def update_progress(self, dt):
        """Memperbarui nilai progress bar."""
        self.progress_value += 5
        
        if self.progress_value >= 100:
            self.progress_value = 100
            self.progress_event.cancel()
            
            # Pindah ke layar 'login'
            self.manager.current = 'login'

class LoginScreen(MDScreen):
    """Layar untuk input Login (hanya definisi, tampilan di file KV)."""
    pass

class MyKivyMDApp(MDApp):
    def build(self):
        # Mengatur tema KivyMD
        self.theme_cls.primary_palette = "Pink" 
        self.theme_cls.theme_style = "Light"

        # Membuat ScreenManager
        sm = ScreenManager()
        
        # Menambahkan layar ke ScreenManager
        sm.add_widget(LoadingScreen(name='loading'))
        sm.add_widget(LoginScreen(name='login'))
        
        return sm

# FIX: Menggunakan _name_ (double underscore) yang benar
if _MyKivyMDApp_ == '_main_':
    MyKivyMDApp().run()