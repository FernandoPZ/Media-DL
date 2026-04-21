import customtkinter as ctk
from tkinter import filedialog
import os

# 1. Configuración general de la apariencia
ctk.set_appearance_mode("System")  # Sigue el tema de tu sistema (Oscuro/Claro)
ctk.set_default_color_theme("blue") # Tema de color de los botones

class ElementGrabberApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 2. Configuración de la ventana principal
        self.title("ElementGrabber Pro")
        self.geometry("600x450")
        self.resizable(False, False)

        # Título de la app
        self.label_titulo = ctk.CTkLabel(self, text="ElementGrabber", font=ctk.CTkFont(size=24, weight="bold"))
        self.label_titulo.pack(pady=(20, 10))

        # 3. Sistema de pestañas (Web vs Local)
        self.pestanas = ctk.CTkTabview(self, width=550, height=300)
        self.pestanas.pack(padx=20, pady=10)

        self.pestanas.add("Descarga Web (YouTube)")
        self.pestanas.add("Conversor Local")

        self.configurar_pestana_web()
        self.configurar_pestana_local()

        # Mensaje de estado general
        self.label_estado = ctk.CTkLabel(self, text="Listo para empezar.", text_color="gray")
        self.label_estado.pack(side="bottom", pady=10)

    def configurar_pestana_web(self):
        """Diseño de la pestaña para descargar de YouTube"""
        pestana = self.pestanas.tab("Descarga Web (YouTube)")

        # Campo para la URL
        self.entrada_url = ctk.CTkEntry(pestana, placeholder_text="Pega el enlace del video aquí...", width=400)
        self.entrada_url.pack(pady=(30, 10))

        # Selector de formato (Video o Audio)
        self.opcion_formato = ctk.CTkSegmentedButton(pestana, values=["Video (MP4)", "Audio (MP3)"])
        self.opcion_formato.set("Video (MP4)") # Valor por defecto
        self.opcion_formato.pack(pady=10)

        # Botón de acción
        self.boton_descargar = ctk.CTkButton(pestana, text="Descargar", command=self.accion_descargar)
        self.boton_descargar.pack(pady=20)

    def configurar_pestana_local(self):
        """Diseño de la pestaña para convertir videos locales a audio"""
        pestana = self.pestanas.tab("Conversor Local")

        self.label_info_local = ctk.CTkLabel(pestana, text="Selecciona un archivo .mp4 de tu computadora\npara extraer su audio.")
        self.label_info_local.pack(pady=(30, 10))

        # Botón para buscar archivo
        self.boton_buscar = ctk.CTkButton(pestana, text="Seleccionar Video", fg_color="gray", hover_color="darkgray", command=self.accion_buscar_archivo)
        self.boton_buscar.pack(pady=10)

        # Etiqueta para mostrar el archivo seleccionado
        self.label_archivo_seleccionado = ctk.CTkLabel(pestana, text="Ningún archivo seleccionado")
        self.label_archivo_seleccionado.pack(pady=5)

        # Botón de acción
        self.boton_convertir = ctk.CTkButton(pestana, text="Convertir a MP3", command=self.accion_convertir)
        self.boton_convertir.pack(pady=20)

    # --- Funciones de Acción (Los "Motores" que programaremos luego) ---
    
    def accion_descargar(self):
        url = self.entrada_url.get()
        formato = self.opcion_formato.get()
        self.label_estado.configure(text=f"Preparando descarga de {formato} para la URL ingresada...")
        # Aquí conectaremos yt-dlp más adelante

    def accion_buscar_archivo(self):
        ruta_archivo = filedialog.askopenfilename(title="Selecciona un video", filetypes=[("Archivos MP4", "*.mp4")])
        if ruta_archivo:
            nombre_archivo = os.path.basename(ruta_archivo)
            self.label_archivo_seleccionado.configure(text=nombre_archivo)
            # Guardamos la ruta oculta en el botón para usarla después
            self.boton_convertir.configure(state="normal")
            self.ruta_local_actual = ruta_archivo

    def accion_convertir(self):
        self.label_estado.configure(text="Iniciando conversión a MP3...")
        # Aquí conectaremos la conversión local

# --- Ejecución ---
if __name__ == "__main__":
    app = ElementGrabberApp()
    app.mainloop()