import tkinter as tk

# --- Configuração Inicial ---
IMAGE_FILE_PATH = "./luffy.gif" 

# --- Funções da Janela ---

def open_new_window_trap(parent_window):
    """
    A ARMADILHA: Cria uma NOVA janela Toplevel (uma "aba").
    """
    print("Botão/X clicado... abrindo nova janela.")
    
    window = tk.Toplevel(parent_window)
    setup_window_ui(window)
    window.transient(parent_window)
    window.grab_set()

def close_this_window(event):
    """
    A FUGA: Fecha a janela que foi clicada.
    """
    print("Imagem clicada... fechando esta janela.")
    window_to_close = event.widget.winfo_toplevel()
    window_to_close.destroy()

def setup_window_ui(window):
    """
    Função reutilizável que desenha todos os componentes
    dentro de qualquer janela.
    """
    window.title("Sem Saída...")
    window.geometry("450x350")
    window.configure(bg='black')

    # --- Widgets (Componentes) ---

    # 1. A Imagem (A Fuga)
    image_label = tk.Label(
        window, 
        image=img,
        bg='black', 
        borderwidth=0, 
        cursor="hand2"
    )
    image_label.image = img 
    image_label.bind("<Button-1>", close_this_window)

    # 2. Frame dos botões
    button_frame = tk.Frame(window, bg='black')
    button_frame.columnconfigure(0, weight=1) 
    button_frame.columnconfigure(1, weight=0)
    button_frame.columnconfigure(2, weight=0)
    button_frame.columnconfigure(3, weight=1)

    # 3. Botão "Ok" (Armadilha)
    ok_button = tk.Button(
        button_frame, 
        text="Ok", 
        width=10, 
        command=lambda: open_new_window_trap(window)
    )
    ok_button.grid(row=0, column=1, padx=5)

    # 4. Botão "Fechar" (Armadilha)
    close_button = tk.Button(
        button_frame, 
        text="Fechar", 
        width=10, 
        command=lambda: open_new_window_trap(window)
    )
    close_button.grid(row=0, column=2, padx=5)

    # --- Protocolo de Fechamento (A Armadilha) ---
    window.protocol("WM_DELETE_WINDOW", lambda: open_new_window_trap(window))

    # --- MUDANÇA DE LAYOUT AQUI ---
    
    # 1. EMPACOTA O FRAME DE BOTÕES PRIMEIRO, NA PARTE DE BAIXO
    button_frame.pack(side='bottom', pady=20, fill='x', padx=20) # <-- MUDANÇA 1

    # 2. EMPACOTA A IMAGEM DEPOIS, PARA PREENCHER O RESTANTE
    image_label.pack(pady=30, expand=True) # <-- MUDANÇA 2 (ordem)
    
    # --- Fim da Mudança ---

    # Centralizar a janela na tela
    window.update_idletasks() 
    w = window.winfo_width()
    h = window.winfo_height()
    sw = window.winfo_screenwidth()
    sh = window.winfo_screenheight()
    x = (sw // 2) - (w // 2)
    y = (sh // 2) - (h // 2)
    window.geometry(f'{w}x{h}+{x}+{y}')


# --- Iniciar o Programa ---

print("Iniciando a janela 'root' principal...")

# 1. Cria a janela principal (root)
root = tk.Tk()

# 2. Carrega a imagem (precisa ser feito DEPOIS de criar a root)
try:
    img = tk.PhotoImage(file=IMAGE_FILE_PATH)
except tk.TclError as e:
    print(f"--- ERRO AO CARREGAR A IMAGEM ---")
    print(f"Erro: {e}")
    print(f"Não foi possível encontrar ou ler o arquivo: {IMAGE_FILE_PATH}")
    print("Verifique se 'luffy.gif' está na mesma pasta do script.")
    print("-----------------------------------")
    root.destroy()
    exit()

# 3. Configura a UI da janela 'root' (a primeira armadilha)
setup_window_ui(root)

# 4. Inicia o loop de eventos
root.mainloop()

print("Programa encerrado.")