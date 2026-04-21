import customtkinter as ctk
from tkinter import filedialog
import os
import threading
import yt_dlp

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class MediaDLApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Media-DL Pro")
        self.geometry("600x450")
        self.resizable(False, False)

        self.label_titulo = ctk.CTkLabel(self, text="Media-DL", font=ctk.CTkFont(size=24, weight="bold"))
        self.label_titulo.pack(pady=(20, 10))

        self.pestanas = ctk.CTkTabview(self, width=550, height=300)
        self.pestanas.pack(padx=20, pady=10)

        self.pestanas.add("Descarga Web")
        self.pestanas.add("Conversor Local")

        self.configurar_pestana_web()
        self.configurar_pestana_local()

        self.label_estado = ctk.CTkLabel(self, text="Listo para empezar.", text_color="gray")
        self.label_estado.pack(side="bottom", pady=10)

    def configurar_pestana_web(self):
        pestana = self.pestanas.tab("Descarga Web")
        self.entrada_url = ctk.CTkEntry(pestana, placeholder_text="Pega el enlace de YouTube aquí...", width=400)
        self.entrada_url.pack(pady=(30, 10))

        self.opcion_formato = ctk.CTkSegmentedButton(pestana, values=["Video (MP4)", "Audio (MP3)"])
        self.opcion_formato.set("Video (MP4)")
        self.opcion_formato.pack(pady=10)

        self.boton_descargar = ctk.CTkButton(pestana, text="Descargar", command=self.accion_descargar)
        self.boton_descargar.pack(pady=20)

    def configurar_pestana_local(self):
        pestana = self.pestanas.tab("Conversor Local")
        self.label_info_local = ctk.CTkLabel(pestana, text="Selecciona un archivo .mp4 de tu computadora\npara extraer su audio.")
        self.label_info_local.pack(pady=(30, 10))

        self.boton_buscar = ctk.CTkButton(pestana, text="Seleccionar Video", fg_color="gray", hover_color="darkgray", command=self.accion_buscar_archivo)
        self.boton_buscar.pack(pady=10)

        self.label_archivo_seleccionado = ctk.CTkLabel(pestana, text="Ningún archivo seleccionado")
        self.label_archivo_seleccionado.pack(pady=5)

        self.boton_convertir = ctk.CTkButton(pestana, text="Convertir a MP3", state="disabled", command=self.accion_convertir)
        self.boton_convertir.pack(pady=20)

    # --- Funciones de Acción Web ---
    
    def accion_descargar(self):
        url = self.entrada_url.get()
        formato = self.opcion_formato.get()

        if not url:
            self.label_estado.configure(text="❌ Error: Por favor ingresa una URL.", text_color="red")
            return

        self.label_estado.configure(text=f"⏳ Descargando {formato}... Por favor espera.", text_color="orange")
        self.boton_descargar.configure(state="disabled") # Desactivamos el botón para evitar dobles clics

        # Creamos un hilo paralelo para la descarga
        hilo = threading.Thread(target=self.proceso_descarga, args=(url, formato))
        hilo.start()

    def proceso_descarga(self, url, formato):
        """Esta función corre en segundo plano para no congelar la app"""
        # Creamos la carpeta 'downloads' si no existe
        if not os.path.exists("downloads"):
            os.makedirs("downloads")

        es_audio = (formato == "Audio (MP3)")
        
        opciones_ydl = {
            'outtmpl': 'downloads/%(title)s.%(ext)s', # Guarda en la carpeta downloads
            'quiet': True, # Evita que la consola se llene de texto
            'noplaylist': True, # Por ahora, descargamos solo un video a la vez
        }

        if es_audio:
            opciones_ydl.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })
        else:
            opciones_ydl.update({
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
                'merge_output_format': 'mp4',
            })

        try:
            with yt_dlp.YoutubeDL(opciones_ydl) as ydl:
                ydl.download([url])
            # Éxito
            self.label_estado.configure(text="✅ ¡Descarga completada! Revisa la carpeta 'downloads'.", text_color="green")
        except Exception as e:
            # Error
            self.label_estado.configure(text="❌ Error en la descarga. Revisa la URL.", text_color="red")
            print(f"Error técnico: {e}")
        finally:
            # Volvemos a activar el botón al terminar
            self.boton_descargar.configure(state="normal")

    # --- Funciones de Acción Local ---

    def accion_buscar_archivo(self):
        ruta_archivo = filedialog.askopenfilename(title="Selecciona un video", filetypes=[("Archivos MP4", "*.mp4")])
        if ruta_archivo:
            nombre_archivo = os.path.basename(ruta_archivo)
            self.label_archivo_seleccionado.configure(text=nombre_archivo)
            self.boton_convertir.configure(state="normal")
            self.ruta_local_actual = ruta_archivo

    def accion_convertir(self):
        self.label_estado.configure(text="Iniciando conversión a MP3...")
        # Aquí conectaremos moviepy después

if __name__ == "__main__":
    app = MediaDLApp()
    app.mainloop()