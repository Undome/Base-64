import tkinter as tk
from tkinter import END, ttk
from Fun.functs import Funcs
import tkinter.messagebox as messagebox
import base64

class Base64controller:

    def __init__(self) -> None:
        pass

    def viewFront(self):

        def encodear():
            texto = encoderInput.get()
            opcion = opcion_var.get()
            veces = veces_var.get()

            def coder(text):
                bits = text.encode('utf-8')
                bytes64 = base64.b64encode(bits)
                salida = bytes64.decode('utf-8')
                return salida

            def decoder(text):
                try:
                    bits = text.encode('utf-8')
                    bytes64 = base64.b64decode(bits)
                    salida = bytes64.decode('utf-8')
                    return salida
                except base64.binascii.Error:
                    return "Error: El texto no está en formato Base64 valido"

            if not texto:
                messagebox.showwarning("Advertencia", "Por favor, ingrese un texto")

            resultado = texto
            for _ in range(veces):
                resultadoTitle.delete(0, END)
                if opcion == "Codificar":
                    resultado = coder(resultado)
                elif opcion == "Decodificar":
                    resultado = decoder(resultado)
            resultadoTitle.insert(END, resultado)

        def limpiar_campo():
            encoderInput.delete(0, END)
            resultadoTitle.delete(0, END)

        root = tk.Tk()
        root.title("Encoder Base 64")
        root.geometry("400x600")
        frm = ttk.Frame(root, padding = 20)
        frm.grid(row = 0, column = 0, sticky = "nsew")
        titleView = ttk.Label(frm, text = "Encoder Base 64", font = ("Helvetica", 16, "bold"))
        titleView.grid(row = 0, columnspan = 2, pady = 10, padx = 60)
        ingresaTitle = ttk.Label(frm, text = "Ingresa lo que quieres Encodear")
        ingresaTitle.grid(row = 1, columnspan = 2, pady = 10)
        encoderInput = ttk.Entry(frm, width = 40)
        encoderInput.grid(row = 2, columnspan = 2, pady = 10)
        queHacerTitle = ttk.Label(frm, text = "Que quieres que haga el Encoder?")
        queHacerTitle.grid(row = 3, columnspan = 2, pady = 10)
        opcion_var = tk.StringVar(value = "Codificar")
        codificarTitle = ttk.Radiobutton(frm, text = "Codificar", variable = opcion_var, value = "Codificar")
        codificarTitle.grid(row = 4, column = 0, pady = 10)
        decodificarTitle = ttk.Radiobutton(frm, text = "Decodificar", variable = opcion_var, value = "Decodificar")
        decodificarTitle.grid(row = 4, column = 1, pady = 10)
        cuantoHacerTitle = ttk.Label(frm, text = "Cuantas veces quieres hacer el Encodeo?")
        cuantoHacerTitle.grid(row = 5, columnspan = 2, pady = 10)
        veces_var = tk.IntVar(value = 1)
        sencilloRadio = ttk.Radiobutton(frm, text = "Una vez", variable = veces_var, value = 1)
        sencilloRadio.grid(row = 6, column = 0, pady = 10)
        dobleRadio = ttk.Radiobutton(frm, text = "Doble encodeo", variable = veces_var, value = 2)
        dobleRadio.grid(row = 6, column = 1, pady = 10)
        vistaTitle = ttk.Label(frm, text = "Abajo se muestra el resultado")
        vistaTitle.grid(row = 7, columnspan = 2, pady = 10)
        resultadoTitle = ttk.Entry(frm, width = 40)
        resultadoTitle.grid(row = 8, columnspan = 2, pady = 10)
        encoderButton = ttk.Button(frm, text = "Encode", command = encodear)
        encoderButton.grid(row = 9, column = 0, pady = 10)
        limpiarButton = ttk.Button(frm, text = "Limpiar", command = limpiar_campo)
        limpiarButton.grid(row = 9, column = 1, pady = 10)
        salirButton = ttk.Button(frm, text = "Salir", command = root.destroy)
        salirButton.grid(row = 10, columnspan = 2, pady = 10)
        root.mainloop()