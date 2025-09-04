import customtkinter as ctk

img = Image.open("/home/pedro/repos/aplike/src/Imagem_do_WhatsApp_de_2023-10-27_as_14.06.22_b1f67b7a-1.jpg")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Ferramenta de Rasterização Serigrafia")
        self.geometry("800x600")

        self.frame = ctk.CTkFrame(self)
        self.frame.pack(padx=20, pady=20, fill="both", expand=True)


        self.btn_open = ctk.CTkButton(self.frame, text="Abrir Imagem", command=self.abrir_imagem)
        self.btn_open.pack(pady=10)


    def abrir_imagem(self):
        # TODO
        print("button clicked")

    def separar_cores(self):
        # TODO
        print("separando cores")

    def preto_branco(self):
        # TODO
        print("aplicando filtro preto e branco")
    
    def exportar_pdf(self):
        # TODO
        print('exportando pdf')


app = App()
app.mainloop()