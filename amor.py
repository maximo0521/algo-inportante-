import tkinter as tk
from tkinter import messagebox
import random

def propuesta_simple():
    root = tk.Tk()
    root.title("¿Quieres ser mi novia?")
    root.geometry("500x300")
    root.configure(bg='pink')
    
    def si_respuesta():
        messagebox.showinfo("¡FELICIDADES!", "¡Eres la mejor! 💖\n¡Ahora somos novios!")
        root.quit()
    
    def no_respuesta():
        messagebox.showwarning("😢", "Por favor reconsidera...")
    
    def mover_no():
        x = random.randint(50, 400)
        y = random.randint(100, 250)
        btn_no.place(x=x, y=y)
    
    # Mensaje
    label = tk.Label(
        root, 
        text="¿Quieres ser mi novia? 💕", 
        font=("Arial", 18, "bold"),
        bg='pink'
    )
    label.pack(pady=50)
    
    # Botones
    btn_si = tk.Button(
        root, 
        text="¡SÍ! 💖", 
        font=("Arial", 14),
        command=si_respuesta,
        bg='lightgreen',
        width=10
    )
    btn_si.pack(side='left', padx=50)
    
    btn_no = tk.Button(
        root, 
        text="No", 
        font=("Arial", 14),
        command=no_respuesta,
        bg='lightcoral',
        width=10
    )
    btn_no.pack(side='right', padx=50)
    
    # Hacer que el botón "No" se mueva
    btn_no.bind("<Enter>", lambda e: mover_no())
    
    root.mainloop()

# Ejecutar la versión simple
propuesta_simple()