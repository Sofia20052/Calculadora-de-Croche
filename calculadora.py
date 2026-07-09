import tkinter as tk

def calcular():
    mao_obra = 2

    linha = float(entry_linha.get())
    outros = float(entry_outros.get())
    tempo = float(entry_tempo.get())

    minutos = tempo / 10
    preco = (minutos * mao_obra) + (linha + outros)

    resultado.config(text=f"R$ {preco:.2f}")

janela = tk.Tk()
janela.title("Calculadora de Amigurumi")
janela.geometry("400x450")
janela.configure(bg="#FFE4EC") 

titulo = tk.Label(
    janela,
    text="Calculadora de Amigurumi",
    bg="#FFE4EC",
    fg="#8B5E83",
    font=("Comic Sans MS", 18, "bold")
)
titulo.pack(pady=20)

def criar_campo(texto):
    tk.Label(
        janela,
        text=texto,
        bg="#FFE4EC",
        fg="#8B5E83",
        font=("Arial", 11, "bold")
    ).pack()

    entrada = tk.Entry(
        janela,
        justify="center",
        font=("Arial", 12),
        bd=0
    )
    entrada.pack(pady=5, ipadx=20, ipady=5)
    return entrada

entry_linha = criar_campo("Valor gasto da linha (R$)")
entry_outros = criar_campo("Outros materiais (R$)")
entry_tempo = criar_campo("Tempo gasto (min)")

botao = tk.Button(
    janela,
    text="Calcular :)",
    command=calcular,
    bg="#FFB6C1",
    fg="white",
    font=("Arial", 12, "bold"),
    bd=0,
    padx=20,
    pady=10
)
botao.pack(pady=20)

resultado = tk.Label(
    janela,
    text="",
    bg="#FFE4EC",
    fg="#D63384",
    font=("Arial", 18, "bold")
)
resultado.pack()

janela.mainloop()