import tkinter as tk
from tkinter import messagebox, ttk
from user_controlller import ver_usuarios, agregar_usuarios, actualizar_usuarios, eliminar_usuarios


class UserApp:
    def __init__(self, username):
        self.username = username
        self.root = tk.Tk()
        self.root.title(f"Bienvenido {username}")
        self.root.geometry("600x400")
        self.root.resizable(True, True)        
        
        self.crear_elementos()
        self.ver_usuarios()
        self.root.mainloop()

    def crear_elementos(self):
        tk.Label(self.root, text=f"Hola, {self.username}",  font=("Arial", 22, "bold")).pack(pady=10)
        tk.Button(self.root, text="Cerrar sesión", width=0, command=self.cerrar_sesion).pack(pady=20, padx=10)

        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=10)


        tk.Button(frame_botones, text="Agregar usuarios", width=20,  command=self.agregar_usuarios).pack(pady=20)
        
        tk.Button(frame_botones, text="Actualizar usuarios", width=20,  command=self.actualizar_usuarios).pack(pady=20)

        tk.Button(frame_botones, text="Eliminar usuarios", width=20, command=self.eliminar_usuarios).pack(pady=20)

        

        tk.Label(self.root, text=f"Lista de usuarios",  font=("Arial", 26, "bold")).pack(pady=10)

        #CREAR TABLA CON TREEVIEW
        self.tree = ttk.Treeview(self.root, columns=("ID", "Usuario"), show="headings", height=10)
        self.tree.heading("ID", text="ID")
        self.tree.heading("Usuario", text="Usuario")
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)



    def ver_usuarios(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        usuarios = ver_usuarios()
        for u in usuarios:
            self.tree.insert("", tk.END, values=u)    

    def agregar_usuarios(self):
        def guardar():
            u = entry_user.get().strip()
            p = entry_pass.get().strip()
            if not u or not p:
                messagebox.showwarning("Campos vacíos", "Ingrese usuario y contraseña.")
                return
            if agregar_usuarios(u, p):
                messagebox.showinfo("Éxito", f"Usuario {u} creado correctamente.")
                self.ver_usuarios()
                ventana.destroy()
            else:
                messagebox.showerror("Error", "No se pudo crear el usuario.")
        
        ventana = tk.Toplevel(self.root)
        ventana.title("Agregar Usuario")
        ventana.geometry("300x200")
        tk.Label(ventana, text="Usuario").pack(pady=5)
        entry_user = tk.Entry(ventana)
        entry_user.pack(pady=5)
        tk.Label(ventana, text="Contraseña").pack(pady=5)
        entry_pass = tk.Entry(ventana, show="*")
        entry_pass.pack(pady=5)
        tk.Button(ventana, text="crear usuario", command=guardar).pack(pady=10)


    def actualizar_usuarios(self):
        messagebox.showinfo("Actualizar usuario", "Funcion")

    def eliminar_usuarios(self):
        messagebox.showinfo("Eliminar usuario", "Funcion")

    def cerrar_sesion(self):
        self.root.destroy()



if __name__ == "__main__":
    App = UserApp("admin")



        