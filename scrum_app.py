import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import os
import time
import threading

DATA_PATH = "data"
os.makedirs(DATA_PATH, exist_ok=True)

# ===================== UTILIDADES =====================

def guardar_excel(nombre, columnas, datos):
    ruta = f"{DATA_PATH}/{nombre}.xlsx"
    if os.path.exists(ruta):
        df = pd.read_excel(ruta)
    else:
        df = pd.DataFrame(columns=columnas)

    df.loc[len(df)] = datos
    df.to_excel(ruta, index=False)

# ===================== APP PRINCIPAL =====================

class ScrumApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Plataforma Scrum - Gestión de Desarrollo de Software")
        self.geometry("1000x650")
        self.configure(bg="#1e1e2e")

        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background="#1e1e2e")
        style.configure("TFrame", background="#1e1e2e")
        style.configure("TLabel", background="#1e1e2e", foreground="white")
        style.configure("TButton", background="#4CAF50", foreground="white")

        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill="both")

        notebook.add(StakeholdersFrame(notebook), text="👥 Equipo")
        notebook.add(ProductBacklogFrame(notebook), text="📋 Product Backlog")
        notebook.add(KanbanFrame(notebook), text="📊 Kanban")
        notebook.add(DailyScrumFrame(notebook), text="🕒 Daily Scrum")
        notebook.add(SprintReviewFrame(notebook), text="✅ Sprint Review")
        notebook.add(SprintTimerFrame(notebook), text="⏱ Sprint Timer")

# ===================== STAKEHOLDERS =====================

class StakeholdersFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        ttk.Label(self, text="Registro de Stakeholders", font=("Arial", 14, "bold")).pack(pady=10)

        self.nombre = ttk.Entry(self)
        self.rol = ttk.Combobox(self, values=["Product Owner", "Scrum Master", "Developer"])

        ttk.Label(self, text="Nombre").pack()
        self.nombre.pack()

        ttk.Label(self, text="Rol").pack()
        self.rol.pack()

        ttk.Button(self, text="Registrar", command=self.guardar).pack(pady=10)

    def guardar(self):
        guardar_excel(
            "stakeholders",
            ["Nombre", "Rol"],
            [self.nombre.get(), self.rol.get()]
        )
        messagebox.showinfo("Éxito", "Stakeholder registrado")

# ===================== PRODUCT BACKLOG =====================

class ProductBacklogFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        ttk.Label(self, text="Product Backlog", font=("Arial", 14, "bold")).pack(pady=10)

        self.historia = tk.Text(self, height=5)
        self.prioridad = ttk.Combobox(self, values=["Alta", "Media", "Baja"])

        ttk.Label(self, text="Historia de Usuario").pack()
        self.historia.pack()

        ttk.Label(self, text="Prioridad").pack()
        self.prioridad.pack()

        ttk.Button(self, text="Agregar Historia", command=self.guardar).pack(pady=10)

    def guardar(self):
        guardar_excel(
            "product_backlog",
            ["Historia", "Prioridad"],
            [self.historia.get("1.0", "end").strip(), self.prioridad.get()]
        )
        messagebox.showinfo("Éxito", "Historia agregada")

# ===================== KANBAN =====================

class KanbanFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        ttk.Label(self, text="Tablero Kanban", font=("Arial", 14, "bold")).pack(pady=10)

        self.tarea = ttk.Entry(self)
        self.estado = ttk.Combobox(self, values=["To Do", "Doing", "Done"])

        ttk.Label(self, text="Tarea").pack()
        self.tarea.pack()

        ttk.Label(self, text="Estado").pack()
        self.estado.pack()

        ttk.Button(self, text="Registrar Tarea", command=self.guardar).pack(pady=10)

    def guardar(self):
        guardar_excel(
            "kanban",
            ["Tarea", "Estado"],
            [self.tarea.get(), self.estado.get()]
        )
        messagebox.showinfo("Éxito", "Tarea registrada")

# ===================== DAILY SCRUM =====================

class DailyScrumFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        ttk.Label(self, text="Daily Scrum", font=("Arial", 14, "bold")).pack(pady=10)

        self.reporte = tk.Text(self, height=6)

        ttk.Label(self, text="¿Qué hiciste ayer? ¿Qué harás hoy? ¿Bloqueos?").pack()
        self.reporte.pack()

        ttk.Button(self, text="Guardar Daily", command=self.guardar).pack(pady=10)

    def guardar(self):
        guardar_excel(
            "daily_scrum",
            ["Reporte"],
            [self.reporte.get("1.0", "end").strip()]
        )
        messagebox.showinfo("Éxito", "Daily Scrum registrado")

# ===================== SPRINT REVIEW =====================

class SprintReviewFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        ttk.Label(self, text="Sprint Review", font=("Arial", 14, "bold")).pack(pady=10)

        self.review = tk.Text(self, height=6)

        ttk.Label(self, text="Resultados del Sprint").pack()
        self.review.pack()

        ttk.Button(self, text="Guardar Review", command=self.guardar).pack(pady=10)

    def guardar(self):
        guardar_excel(
            "sprint_review",
            ["Review"],
            [self.review.get("1.0", "end").strip()]
        )
        messagebox.showinfo("Éxito", "Sprint Review guardado")

# ===================== SPRINT TIMER =====================

class SprintTimerFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.tiempo = 0
        self.running = False

        ttk.Label(self, text="Reloj de Sprint", font=("Arial", 14, "bold")).pack(pady=10)

        self.label = ttk.Label(self, text="00:00:00", font=("Arial", 24))
        self.label.pack(pady=20)

        ttk.Button(self, text="Iniciar", command=self.start).pack(side="left", padx=10)
        ttk.Button(self, text="Detener", command=self.stop).pack(side="left", padx=10)

    def start(self):
        if not self.running:
            self.running = True
            threading.Thread(target=self.run, daemon=True).start()

    def stop(self):
        self.running = False

    def run(self):
        while self.running:
            time.sleep(1)
            self.tiempo += 1
            h, r = divmod(self.tiempo, 3600)
            m, s = divmod(r, 60)
            self.label.config(text=f"{h:02}:{m:02}:{s:02}")

# ===================== EJECUCIÓN =====================

if __name__ == "__main__":
    app = ScrumApp()
    app.mainloop()
