import tkinter as tk

ventana = tk.Tk()
ventana.title("Calculadora Basica")
ventana.geometry("600x400")

# Configuración de peso para columnas y filas (permite que los botones se estiren)
for i in range(3):
    ventana.columnconfigure(i, weight=2)
ventana.columnconfigure(3, weight=1)

for i in range(5):
    ventana.rowconfigure(i, weight=1)

def escribir(valor):
    txt_numeros.insert(tk.END, valor)

def resultado():
    try:
        expresion = txt_numeros.get()
        respuesta = eval(expresion)
        txt_numeros.delete(0, tk.END)
        txt_numeros.insert(tk.END, respuesta)
    except Exception:
        txt_numeros.delete(0, tk.END)
        txt_numeros.insert(tk.END, "Error")

# Pantalla principal
txt_numeros = tk.Entry(ventana, bg="lightblue", font=("Arial", 30), justify="right")
txt_numeros.grid(row=0, column=0, columnspan=4, sticky="nsew")

# Fila 1
btn_7 = tk.Button(ventana, text="7", bg="gold", font=("Arial", 26), command=lambda: escribir("7")) 
btn_7.grid(row=1, column=0, sticky="nsew")

btn_8 = tk.Button(ventana, text="8", bg="gold", font=("Arial", 26), command=lambda: escribir("8"))
btn_8.grid(row=1, column=1, sticky="nsew")

btn_9 = tk.Button(ventana, text="9", bg="gold", font=("Arial", 26), command=lambda: escribir("9"))
btn_9.grid(row=1, column=2, sticky="nsew")

btn_multiplicar = tk.Button(ventana, text="*", bg="pink", font=("Arial", 26), command=lambda: escribir("*"))
btn_multiplicar.grid(row=1, column=3, sticky="nsew")

# Fila 2
btn_4 = tk.Button(ventana, text="4", bg="gold", font=("Arial", 26), command=lambda: escribir("4"))
btn_4.grid(row=2, column=0, sticky="nsew")

btn_5 = tk.Button(ventana, text="5", bg="gold", font=("Arial", 26), command=lambda: escribir("5"))
btn_5.grid(row=2, column=1, sticky="nsew")

btn_6 = tk.Button(ventana, text="6", bg="gold", font=("Arial", 26), command=lambda: escribir("6"))
btn_6.grid(row=2, column=2, sticky="nsew")

btn_dividir = tk.Button(ventana, text="/", bg="pink", font=("Arial", 26), command=lambda: escribir("/"))
btn_dividir.grid(row=2, column=3, sticky="nsew")

# Fila 3
btn_1 = tk.Button(ventana, text="1", bg="gold", font=("Arial", 26), command=lambda: escribir("1"))
btn_1.grid(row=3, column=0, sticky="nsew")

btn_2 = tk.Button(ventana, text="2", bg="gold", font=("Arial", 26), command=lambda: escribir("2"))
btn_2.grid(row=3, column=1, sticky="nsew")

btn_3 = tk.Button(ventana, text="3", bg="gold", font=("Arial", 26), command=lambda: escribir("3"))
btn_3.grid(row=3, column=2, sticky="nsew")

btn_restar = tk.Button(ventana, text="-", bg="pink", font=("Arial", 26), command=lambda: escribir("-"))
btn_restar.grid(row=3, column=3, sticky="nsew")

# Fila 4
btn_0 = tk.Button(ventana, text="0", bg="gold", font=("Arial", 26), command=lambda: escribir("0"))
btn_0.grid(row=4, column=0, sticky="nsew")

btn_punto = tk.Button(ventana, text=".", bg="gold", font=("Arial", 26), command=lambda: escribir("."))
btn_punto.grid(row=4, column=1, sticky="nsew")

btn_igual = tk.Button(ventana, text="=", bg="gold", font=("Arial", 26), command=resultado)
btn_igual.grid(row=4, column=2, sticky="nsew")

btn_sumar = tk.Button(ventana, text="+", bg="pink", font=("Arial", 26), command=lambda: escribir("+"))
btn_sumar.grid(row=4, column=3, sticky="nsew")

ventana.mainloop()
