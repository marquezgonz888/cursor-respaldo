import tkinter as tk
from tkinter import ttk, messagebox
import math

class CalculadorUnidades:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculador de Conversiones de Unidades")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Configurar el estilo
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        style.configure('TEntry', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10))
        
        # Variables para almacenar los valores
        self.litros_var = tk.StringVar()
        self.galones_var = tk.StringVar()
        self.kw_var = tk.StringVar()
        self.hp_var = tk.StringVar()
        self.metros_var = tk.StringVar()
        self.pies_var = tk.StringVar()
        self.pulgadas_var = tk.StringVar()
        
        self.crear_interfaz()
        
    def crear_interfaz(self):
        # Título principal
        titulo = tk.Label(self.root, text="Calculador de Conversiones de Unidades", 
                         font=('Arial', 16, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        titulo.pack(pady=20)
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Sección 1: Litros a Galones
        self.crear_seccion_litros_galones(main_frame)
        
        # Sección 2: Kilovatios a HP
        self.crear_seccion_kw_hp(main_frame)
        
        # Sección 3: Metros a Pies/Pulgadas
        self.crear_seccion_metros_pies(main_frame)
        
    def crear_seccion_litros_galones(self, parent):
        # Frame para litros y galones
        frame_lg = tk.LabelFrame(parent, text="Conversión de Volumen", 
                               font=('Arial', 12, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        frame_lg.pack(fill='x', pady=10, padx=10)
        
        # Grid para organizar los elementos
        frame_lg.columnconfigure(0, weight=1)
        frame_lg.columnconfigure(1, weight=1)
        
        # Litros (izquierda)
        tk.Label(frame_lg, text="Litros (L):", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').grid(row=0, column=0, pady=5, padx=10, sticky='w')
        
        entry_litros = tk.Entry(frame_lg, textvariable=self.litros_var, font=('Arial', 12),
                               width=15, relief='solid', bd=1)
        entry_litros.grid(row=1, column=0, pady=5, padx=10, sticky='ew')
        entry_litros.bind('<Return>', lambda e: self.convertir_litros_a_galones())
        entry_litros.bind('<KeyRelease>', lambda e: self.convertir_litros_a_galones())
        
        # Galones (derecha)
        tk.Label(frame_lg, text="Galones Americanos (gal):", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').grid(row=0, column=1, pady=5, padx=10, sticky='w')
        
        entry_galones = tk.Entry(frame_lg, textvariable=self.galones_var, font=('Arial', 12),
                                width=15, relief='solid', bd=1)
        entry_galones.grid(row=1, column=1, pady=5, padx=10, sticky='ew')
        entry_galones.bind('<Return>', lambda e: self.convertir_galones_a_litros())
        entry_galones.bind('<KeyRelease>', lambda e: self.convertir_galones_a_litros())
        
    def crear_seccion_kw_hp(self, parent):
        # Frame para kilovatios y HP
        frame_kw = tk.LabelFrame(parent, text="Conversión de Potencia", 
                               font=('Arial', 12, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        frame_kw.pack(fill='x', pady=10, padx=10)
        
        # Grid para organizar los elementos
        frame_kw.columnconfigure(0, weight=1)
        frame_kw.columnconfigure(1, weight=1)
        
        # Kilovatios (izquierda)
        tk.Label(frame_kw, text="Kilovatios (kW):", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').grid(row=0, column=0, pady=5, padx=10, sticky='w')
        
        entry_kw = tk.Entry(frame_kw, textvariable=self.kw_var, font=('Arial', 12),
                           width=15, relief='solid', bd=1)
        entry_kw.grid(row=1, column=0, pady=5, padx=10, sticky='ew')
        entry_kw.bind('<Return>', lambda e: self.convertir_kw_a_hp())
        entry_kw.bind('<KeyRelease>', lambda e: self.convertir_kw_a_hp())
        
        # HP (derecha)
        tk.Label(frame_kw, text="Caballos de Fuerza (HP):", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').grid(row=0, column=1, pady=5, padx=10, sticky='w')
        
        entry_hp = tk.Entry(frame_kw, textvariable=self.hp_var, font=('Arial', 12),
                           width=15, relief='solid', bd=1)
        entry_hp.grid(row=1, column=1, pady=5, padx=10, sticky='ew')
        entry_hp.bind('<Return>', lambda e: self.convertir_hp_a_kw())
        entry_hp.bind('<KeyRelease>', lambda e: self.convertir_hp_a_kw())
        
    def crear_seccion_metros_pies(self, parent):
        # Frame para metros y pies/pulgadas
        frame_mp = tk.LabelFrame(parent, text="Conversión de Longitud", 
                               font=('Arial', 12, 'bold'), bg='#f0f0f0', fg='#2c3e50')
        frame_mp.pack(fill='x', pady=10, padx=10)
        
        # Grid para organizar los elementos
        frame_mp.columnconfigure(0, weight=1)
        frame_mp.columnconfigure(1, weight=1)
        
        # Metros (izquierda)
        tk.Label(frame_mp, text="Metros (m):", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').grid(row=0, column=0, pady=5, padx=10, sticky='w')
        
        entry_metros = tk.Entry(frame_mp, textvariable=self.metros_var, font=('Arial', 12),
                               width=15, relief='solid', bd=1)
        entry_metros.grid(row=1, column=0, pady=5, padx=10, sticky='ew')
        entry_metros.bind('<Return>', lambda e: self.convertir_metros_a_pies_pulgadas())
        entry_metros.bind('<KeyRelease>', lambda e: self.convertir_metros_a_pies_pulgadas())
        
        # Frame para pies y pulgadas (derecha)
        frame_pies_pulgadas = tk.Frame(frame_mp, bg='#f0f0f0')
        frame_pies_pulgadas.grid(row=0, column=1, rowspan=2, pady=5, padx=10, sticky='ew')
        
        # Pies
        tk.Label(frame_pies_pulgadas, text="Pies (ft):", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(anchor='w')
        
        entry_pies = tk.Entry(frame_pies_pulgadas, textvariable=self.pies_var, font=('Arial', 12),
                             width=15, relief='solid', bd=1)
        entry_pies.pack(pady=2)
        entry_pies.bind('<Return>', lambda e: self.convertir_pies_pulgadas_a_metros())
        entry_pies.bind('<KeyRelease>', lambda e: self.convertir_pies_pulgadas_a_metros())
        
        # Pulgadas
        tk.Label(frame_pies_pulgadas, text="Pulgadas (in):", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0', fg='#2c3e50').pack(anchor='w')
        
        entry_pulgadas = tk.Entry(frame_pies_pulgadas, textvariable=self.pulgadas_var, font=('Arial', 12),
                                 width=15, relief='solid', bd=1)
        entry_pulgadas.pack(pady=2)
        entry_pulgadas.bind('<Return>', lambda e: self.convertir_pies_pulgadas_a_metros())
        entry_pulgadas.bind('<KeyRelease>', lambda e: self.convertir_pies_pulgadas_a_metros())
        
    def convertir_litros_a_galones(self):
        try:
            if self.litros_var.get().strip():
                litros = float(self.litros_var.get())
                galones = litros * 0.264172  # Factor de conversión
                self.galones_var.set(str(int(galones)))
        except ValueError:
            pass
            
    def convertir_galones_a_litros(self):
        try:
            if self.galones_var.get().strip():
                galones = int(self.galones_var.get())
                litros = galones / 0.264172  # Factor de conversión
                self.litros_var.set(f"{litros:.4f}")
        except ValueError:
            pass
            
    def convertir_kw_a_hp(self):
        try:
            if self.kw_var.get().strip():
                kw = float(self.kw_var.get())
                hp = kw * 1.341022  # Factor de conversión
                self.hp_var.set(str(int(hp)))
        except ValueError:
            pass
            
    def convertir_hp_a_kw(self):
        try:
            if self.hp_var.get().strip():
                hp = int(self.hp_var.get())
                kw = hp / 1.341022  # Factor de conversión
                self.kw_var.set(f"{kw:.4f}")
        except ValueError:
            pass
            
    def convertir_metros_a_pies_pulgadas(self):
        try:
            if self.metros_var.get().strip():
                metros = float(self.metros_var.get())
                pies_totales = metros * 3.28084  # Factor de conversión
                pies = int(pies_totales)
                pulgadas = int((pies_totales - pies) * 12)
                self.pies_var.set(str(pies))
                self.pulgadas_var.set(str(pulgadas))
        except ValueError:
            pass
            
    def convertir_pies_pulgadas_a_metros(self):
        try:
            pies_val = self.pies_var.get().strip()
            pulgadas_val = self.pulgadas_var.get().strip()
            
            if pies_val or pulgadas_val:
                pies = int(pies_val) if pies_val else 0
                pulgadas = int(pulgadas_val) if pulgadas_val else 0
                
                pies_totales = pies + (pulgadas / 12)
                metros = pies_totales / 3.28084
                self.metros_var.set(f"{metros:.4f}")
        except ValueError:
            pass

def main():
    root = tk.Tk()
    app = CalculadorUnidades(root)
    root.mainloop()

if __name__ == "__main__":
    main() 