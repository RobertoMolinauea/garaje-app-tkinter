import tkinter as tk
from tkinter import ttk, messagebox
from servicios.garaje_servicio import GarajeServicio


class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Básico de Gestión de Garaje")
        self.root.geometry("700x450")
        self.root.resizable(False, False)

        self.servicio = GarajeServicio()

        self.crear_interfaz()

    def crear_interfaz(self):
        titulo = tk.Label(
            self.root,
            text="Sistema Básico de Gestión de Garaje",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=10)

        frame_formulario = tk.Frame(self.root)
        frame_formulario.pack(pady=10)

        tk.Label(frame_formulario, text="Placa:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.entry_placa = tk.Entry(frame_formulario, width=30)
        self.entry_placa.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_formulario, text="Marca:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.entry_marca = tk.Entry(frame_formulario, width=30)
        self.entry_marca.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(frame_formulario, text="Propietario:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.entry_propietario = tk.Entry(frame_formulario, width=30)
        self.entry_propietario.grid(row=2, column=1, padx=10, pady=5)

        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)

        btn_agregar = tk.Button(
            frame_botones,
            text="Agregar vehículo",
            command=self.agregar_vehiculo,
            width=18
        )
        btn_agregar.grid(row=0, column=0, padx=10)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar",
            command=self.limpiar_campos,
            width=18
        )
        btn_limpiar.grid(row=0, column=1, padx=10)

        self.tabla = ttk.Treeview(
            self.root,
            columns=("placa", "marca", "propietario"),
            show="headings",
            height=10
        )

        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.column("placa", width=150, anchor="center")
        self.tabla.column("marca", width=180, anchor="center")
        self.tabla.column("propietario", width=220, anchor="center")

        self.tabla.pack(pady=15)

    def agregar_vehiculo(self):
        placa = self.entry_placa.get().strip()
        marca = self.entry_marca.get().strip()
        propietario = self.entry_propietario.get().strip()

        if placa == "" or marca == "" or propietario == "":
            messagebox.showwarning("Campos vacíos", "Complete todos los campos.")
            return

        self.servicio.agregar_vehiculo(placa, marca, propietario)
        self.actualizar_tabla()
        self.limpiar_campos()

        messagebox.showinfo("Éxito", "Vehículo registrado correctamente.")

    def actualizar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for vehiculo in self.servicio.obtener_vehiculos():
            self.tabla.insert(
                "",
                tk.END,
                values=(vehiculo.placa, vehiculo.marca, vehiculo.propietario)
            )

    def limpiar_campos(self):
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)