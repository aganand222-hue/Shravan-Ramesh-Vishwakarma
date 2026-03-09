import customtkinter as ctk

class ScrollingCalculator(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Calculator")
        self.geometry("350x450")
        self.attributes("-topmost", True)
        self.resizable(False, False)

        self.display = ctk.CTkEntry(self, font=("Arial", 22), height=60, justify="right")
        self.display.pack(fill="x", padx=10, pady=20)

        btn_f = ctk.CTkFrame(self)
        btn_f.pack(expand=True, fill="both", padx=10, pady=10)
        
        btns = ['7','8','9','/','4','5','6','*','1','2','3','-','C','0','=','+']
        r, c = 0, 0
        for b in btns:
            ctk.CTkButton(btn_f, text=b, width=70, height=60, font=("Arial", 18), 
                          command=lambda x=b: self.click(x)).grid(row=r, column=c, padx=5, pady=5)
            c+=1
            if c>3: c=0; r+=1

    def click(self, v):
        current = self.display.get()
        if v == "=":
            if not current: return 
            try: 
                res = eval(current) 
                self.display.delete(0, 'end')
                self.display.insert(0, str(res))
            except: 
                self.display.delete(0, 'end')
                self.display.insert(0, "Error")
        elif v == "C": 
            self.display.delete(0, 'end')
        else: 
            self.display.insert('end', v)
            self.display.xview_moveto(1.0)