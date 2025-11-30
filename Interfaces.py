import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk 
from datetime import datetime
import os

# ====================================================================
# *** 1. CONFIGURACIÓN Y CONSTANTES (Globales ESENCIALES) ***
# ====================================================================

# --- Credenciales y Estado de la Aplicación ---
GLOBAL_USUARIO = "Cesar"
GLOBAL_CONTRA = "1234"
GLOBAL_CORREO = "cesar@fresitamakeup.com" # Variable de Perfil
META_VENTAS_DIARIAS = 15 
MENU_VISIBLE = True # Estado del menú

# --- Archivos de Datos ---
ARCH_VENTAS = "ventas.txt"
ARCH_INVENTARIO = "inventario.txt"
ARCH_PROVEEDORES = "proveedores.txt"
ARCH_HORARIOS = "horarios.txt"
ARCH_REPORTES = "reportes.txt"
ARCH_CONTACTOS = "contactos.txt"

# --- Rutas de Imágenes (¡CORREGIDO: Dos imágenes diferentes!) ---
IMG_PATHS = [
    ("logo_header", "Empresa Logo.jpg", (90, 90)),   # Logo Pequeño para el Encabezado
    ("logo_inicio", "maquillaje.jpg", (400, 200)), # Imagen Grande para la Página de Inicio
    ("carrito", "carrito.png", (70, 70)),
    ("provedores", "provedores.png", (70, 70)),
    ("reloj", "reloj.png", (70, 70)),
    ("ayuda", "ayuda.png", (70, 70)),
    ("usuario", "usuario.png", (70, 70)),
    ("copyright", "copyright.png", (30, 30)),
    ("facebook", "facebook.png", (30, 30)),
    ("instagram", "instagram.png", (30, 30)),
]

# --- Variables de la GUI ---
root = None
GLOBAL_IMAGES = {}
content_frame = None
menu_frame = None
frame_app = None 
frame_login = None 

# ====================================================================
# *** 2. FUNCIONES DE ARCHIVO Y UTILIDADES ***
# ====================================================================

def guardar_linea(archivo, linea):
    """Escribe una línea al final del archivo."""
    with open(archivo, "a", encoding="utf-8") as f:
        f.write(linea + "\n")

def leer_lineas(archivo):
    """
    Lee todas las líneas del archivo. Crea el archivo si no existe, 
    usando un try/except mínimo para manejar la primera lectura.
    """
    if not os.path.exists(archivo):
        # Intentamos crearlo
        try:
            open(archivo, 'w').close()
            return []
        except OSError:
            messagebox.showerror("Error", f"No se pudo crear el archivo: {archivo}")
            return []
            
    with open(archivo, "r", encoding="utf-8") as f:
        contenido = [l.strip() for l in f.readlines() if l.strip()]
    return contenido

def cargar_imagen(ruta, size):
    """Carga y redimensiona una imagen."""
    # SIN try/except: Si la imagen no está, el programa fallará.
    img = Image.open(ruta)
    return ImageTk.PhotoImage(img.resize(size, Image.Resampling.LANCZOS))

# ====================================================================
# *** 3. LÓGICA DE GEOMETRÍA Y MENÚ ***
# ====================================================================

def limpiar_contenido():
    """Destruye los widgets del área de contenido."""
    global content_frame
    if content_frame is not None:
        for w in content_frame.winfo_children():
            w.destroy()

def ajustar_geometria_menu_visible():
    global root, content_frame, menu_frame
    if frame_app is None or frame_app.winfo_ismapped() == 0: return

    root.update_idletasks()
    ancho_root = root.winfo_width()
    alto_root = root.winfo_height()
    alto_header = 100
    alto_footer = 40
    ancho_menu = 220 

    alto_contenido = alto_root - alto_header - alto_footer
    ancho_contenido = ancho_root - ancho_menu
    
    menu_frame.place(x=0, y=alto_header, width=ancho_menu, height=alto_contenido)
    content_frame.place(x=ancho_menu, y=alto_header, width=ancho_contenido, height=alto_contenido)

def ajustar_geometria_menu_oculto():
    global root, content_frame, menu_frame
    if frame_app is None or frame_app.winfo_ismapped() == 0: return

    root.update_idletasks()
    ancho_root = root.winfo_width()
    alto_root = root.winfo_height()
    alto_header = 100
    alto_footer = 40
    
    alto_contenido = alto_root - alto_header - alto_footer
    
    menu_frame.place_forget()
    content_frame.place(x=0, y=alto_header, width=ancho_root, height=alto_contenido)

def ajustar_geometria_responsive(event):
    global MENU_VISIBLE
    if MENU_VISIBLE:
        ajustar_geometria_menu_visible()
    else:
        ajustar_geometria_menu_oculto()

def toggle_menu():
    global menu_frame, MENU_VISIBLE
    
    if MENU_VISIBLE:
        ajustar_geometria_menu_oculto()
        MENU_VISIBLE = False
    else:
        ajustar_geometria_menu_visible()
        MENU_VISIBLE = True
        
# ====================================================================
# *** 4. LÓGICA DE LOGIN Y CONSTRUCCIÓN DE LA APP ***
# ====================================================================

def validar_login(entry_user, entry_pass, label_login_msg):
    """Valida credenciales y realiza la transición."""
    global GLOBAL_USUARIO, GLOBAL_CONTRA
    u = entry_user.get().strip()
    c = entry_pass.get().strip()
    
    if u == GLOBAL_USUARIO and c == GLOBAL_CONTRA:
        construir_app()
        frame_login.place_forget()
        frame_app.place(relwidth=1, relheight=1)
        ajustar_geometria_menu_visible() 
        mostrar_inicio()
    else:
        label_login_msg.config(text="Usuario o contraseña incorrectos")

def setup_login_ui():
    """Configura la interfaz de login."""
    global frame_login
    
    login_container = tk.Frame(frame_login, bg="#FFD8E4", padx=50, pady=50, bd=5, relief="raised")
    login_container.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(login_container, text="INICIAR SESIÓN", font=("Arial", 22, "bold"),
             bg="#FFD8E4", fg="#CC0066").pack(pady=20)
    
    tk.Label(login_container, text="Usuario:", bg="#FFD8E4").pack(anchor="w")
    entry_user = tk.Entry(login_container, width=30, font=("Arial", 12))
    entry_user.pack(pady=5)
    
    tk.Label(login_container, text="Contraseña:", bg="#FFD8E4").pack(anchor="w")
    entry_pass = tk.Entry(login_container, width=30, font=("Arial", 12), show="*")
    entry_pass.pack(pady=5)
    
    label_login_msg = tk.Label(login_container, text="", bg="#FFD8E4", fg="red")
    label_login_msg.pack(pady=10)
    
    cmd = lambda: validar_login(entry_user, entry_pass, label_login_msg)
    tk.Button(login_container, text="Ingresar", bg="#FF66B3", fg="white", 
              font=("Arial", 12, "bold"), width=15, command=cmd).pack(pady=15)

def construir_app():
    """Crea los frames (Header, Menu, Content) de la aplicación."""
    global frame_app, menu_frame, content_frame
    
    # --- Header ---
    header = tk.Frame(frame_app, bg="#FFB3D9", height=100); header.pack(fill="x", side="top")

    # Botón de Menú
    tk.Button(header, text="☰ MENÚ", font=("Arial", 14),
              bg="#FF66B3", fg="white", relief="flat", command=toggle_menu).place(x=12, y=30) 
              
    # IMAGEN DEL ENCABEZADO: Usamos 'logo_header' (Empresa Logo.jpg)
    tk.Label(header, image=GLOBAL_IMAGES["logo_header"], bg="#FFB3D9").place(x=120, y=5) 
    
    title_frame = tk.Frame(header, bg="#FFB3D9")
    title_frame.place(relx=0.5, rely=0.5, anchor="center")
    
    tk.Label(title_frame, text="FRESITA MAKEUP", bg="#FFB3D9",
                             fg="#8C0030", font=("Helvetica", 28, "bold")).pack() 
    
    tk.Label(title_frame, text="✨ Tu Brillo, Nuestro Negocio ✨", bg="#FFB3D9",
                             fg="#8C0030", font=("Arial", 12, "italic")).pack() 

    # --- Footer ---
    footer = tk.Frame(frame_app, bg="#FFB3D9", height=40); footer.pack(side="bottom", fill="x")
    tk.Label(footer, image=GLOBAL_IMAGES["copyright"], bg="#FFB3D9").pack(side="left", padx=(10, 5), pady=5)
    tk.Label(footer, text="Fresita Makeup © | Sistema de Gestión", bg="#FFB3D9", 
             fg="white", font=("Arial", 10)).pack(side="left", padx=5)
    tk.Label(footer, image=GLOBAL_IMAGES["instagram"], bg="#FFB3D9").pack(side="right", padx=(5, 10), pady=5)
    tk.Label(footer, image=GLOBAL_IMAGES["facebook"], bg="#FFB3D9").pack(side="right", padx=5, pady=5)
    
    # --- Menu lateral y Content Area ---
    menu_frame = tk.Frame(frame_app, bg="#FF99CC", width=220)
    content_frame = tk.Frame(frame_app, bg="white")
    
    # --- Botones del menú ---
    menu_items = [
        ("🏠 Pag. de Inicio", mostrar_inicio), 
        ("📧 Formulario de Contacto", mostrar_contacto), 
        ("👤 Perfil de Usuario", mostrar_perfil), 
        ("💰 Registro de Ventas", mostrar_ventas), 
        ("📦 Inventario", mostrar_inventario),
        ("🚚 Proveedores", mostrar_proveedores), 
        ("⏰ Horarios", mostrar_horarios), 
        ("📈 Desempeño y Metas", mostrar_reportes),
        ("❤️ Apoyos", mostrar_apoyos), 
    ]
    for label, func in menu_items:
        tk.Button(menu_frame, text=label, bg="#FF66B3", fg="white", 
                  font=("Arial", 12), width=24, height=2, relief="flat", command=func).pack(pady=4, padx=10, fill="x")

# ====================================================================
# *** 5. APARTADOS DE LA APLICACIÓN (Funciones de Contenido) ***
# ====================================================================

## 1) PAG. DE INICIO 
def mostrar_inicio():
    limpiar_contenido()
    container = tk.Frame(content_frame, bg="white", padx=30, pady=30); container.pack(fill="both", expand=True)

    tk.Label(container, text="Bienvenido a Fresita Makeup 💄", font=("Arial", 24, "bold"), bg="white", fg="#CC0066").pack(anchor="w", pady=(0, 20))
    
    tk.Label(container, text="🌸 Misión de FresitaMKP:", font=("Arial", 16, "bold"), bg="white", fg="#333").pack(anchor="w")
    mision = "Brindar a cada clienta productos de maquillaje accesibles, de calidad y en tendencia, ofreciendo una experiencia de compra cercana, confiable y con un toque único y creativo que haga sentir especial a cada persona."
    tk.Label(container, text=mision, wraplength=600, justify="left", bg="white").pack(anchor="w", pady=(2,15))
    
    tk.Label(container, text="🍓 Visión de FresitaMKP:", font=("Arial", 16, "bold"), bg="white", fg="#333").pack(anchor="w")
    vision = "Convertirse en un emprendimiento juvenil sólido y reconocido en el mundo de la belleza, creciendo con una comunidad de clientas fieles y empoderadas, y llegar a ser una marca inspiradora que motive a más jóvenes a perseguir sus sueños y proyectos."
    tk.Label(container, text=vision, wraplength=600, justify="left", bg="white").pack(anchor="w", pady=(2,15))

    tk.Label(container, text="Datos de la Empresa:", font=("Arial", 16, "bold"), bg="white", fg="#333").pack(anchor="w")
    datos = "Dirección: CBTIS 260\nTeléfono: 22-12-78-60-00\nCódigo Postal: 72480"
    tk.Label(container, text=datos, bg="white", justify="left").pack(anchor="w", pady=(6,0))

    # --- IMAGEN GRANDE DE INICIO: Usamos 'logo_inicio' (maquillaje.JPEG) ---
    logo_mini_frame = tk.Frame(container, bg="white")
    logo_mini_frame.pack(pady=20, anchor="center") # Centrado
    tk.Label(logo_mini_frame, image=GLOBAL_IMAGES["logo_inicio"], bg="white").pack()

## 2) FORMULARIO DE CONTACTO
def mostrar_contacto():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)

    tk.Label(frm, text="📧 Formulario de Contacto (Feedback)", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(anchor="w", pady=(0, 10))
    
    tk.Label(frm, text="Tu Correo:", bg="white").pack(anchor="w")
    e_correo = tk.Entry(frm, width=50); e_correo.pack(anchor="w")
    
    tk.Label(frm, text="Mensaje / Sugerencia:", bg="white").pack(anchor="w", pady=(8,0))
    t_mensaje = tk.Text(frm, width=60, height=4); t_mensaje.pack(anchor="w")

    def enviar_contacto():
        correo = e_correo.get().strip()
        mensaje = t_mensaje.get("1.0", "end").strip()
        if correo == "" or mensaje == "":
            messagebox.showwarning("Atención", "Completa ambos campos.")
            return
        
        # Uso de datetime
        guardar_linea(ARCH_CONTACTOS, f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}|{correo}|{mensaje}")
        
        messagebox.showinfo("Enviado", "Tu mensaje de feedback ha sido registrado.")
        e_correo.delete(0,"end"); t_mensaje.delete("1.0","end")
        mostrar_contacto()

    tk.Button(frm, text="Enviar Feedback", bg="#FF66B3", fg="white", command=enviar_contacto).pack(pady=12, anchor="w")
    
    contactos = leer_lineas(ARCH_CONTACTOS)
    tk.Label(frm, text="Últimos Feedback Registrados:", font=("Arial", 12, "bold"), bg="white").pack(anchor="w", pady=(10, 5))
    lb = tk.Listbox(frm, width=80, height=3); lb.pack(padx=6, pady=6, anchor="w")
    for c in contactos[-3:]:
        lb.insert("end", c)

## 3) PERFIL DE USUARIO
def mostrar_perfil():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)

    header = tk.Frame(frm, bg="white"); header.pack(fill="x", pady=(0, 10))
    
    if "usuario" in GLOBAL_IMAGES:
        tk.Label(header, image=GLOBAL_IMAGES["usuario"], bg="white").pack(side="left", padx=10) 
    
    tk.Label(header, text="👤 Perfil de Usuario", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(side="left", padx=6)
    
    # Se inicializan los campos con los globales, sin declarar 'global' aquí.
    e_user = tk.Entry(frm, width=40); e_user.insert(0, GLOBAL_USUARIO)
    e_correo = tk.Entry(frm, width=40); e_correo.insert(0, GLOBAL_CORREO)
    e_pass = tk.Entry(frm, width=40, show="*"); e_pass.insert(0, GLOBAL_CONTRA)

    tk.Label(frm, text="Nombre de usuario:", bg="white").pack(anchor="w", pady=(8, 0)); e_user.pack(anchor="w")
    tk.Label(frm, text="Correo Electrónico:", bg="white").pack(anchor="w", pady=(8, 0)); e_correo.pack(anchor="w")
    tk.Label(frm, text="Contraseña:", bg="white").pack(anchor="w", pady=(8, 0)); e_pass.pack(anchor="w")

    def guardar_perfil():
        # Se requiere 'global' SÓLO porque vamos a REASIGNAR las variables.
        global GLOBAL_USUARIO, GLOBAL_CONTRA, GLOBAL_CORREO
        
        nuevo_user = e_user.get().strip()
        nuevo_pass = e_pass.get().strip()
        nuevo_correo = e_correo.get().strip()
        
        if nuevo_user == "" or nuevo_pass == "" or nuevo_correo == "":
            messagebox.showwarning("Atención", "Usuario, contraseña y correo no pueden estar vacíos.")
            return

        GLOBAL_USUARIO = nuevo_user
        GLOBAL_CONTRA = nuevo_pass
        GLOBAL_CORREO = nuevo_correo
        
        messagebox.showinfo("Guardado", "Perfil actualizado con éxito.")

    tk.Button(frm, text="Actualizar Perfil", bg="#FF66B3", fg="white", command=guardar_perfil).pack(pady=12, anchor="w")

## 4) REGISTRO DE VENTAS
def mostrar_ventas():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)

    header = tk.Frame(frm, bg="white"); header.pack(fill="x", pady=(0, 10))
    tk.Label(header, image=GLOBAL_IMAGES["carrito"], bg="white").pack(side="left", padx=10)
    tk.Label(header, text="Registro de Ventas", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(side="left", padx=6)

    input_frame = tk.Frame(frm, bg="white"); input_frame.pack(anchor="w", pady=10)
    
    tk.Label(input_frame, text="Cliente:", bg="white").grid(row=0, column=0, sticky="w", padx=6, pady=4)
    e_cliente = tk.Entry(input_frame, width=30); e_cliente.grid(row=0, column=1, padx=6, pady=4)
    
    tk.Label(input_frame, text="Producto:", bg="white").grid(row=1, column=0, sticky="w", padx=6, pady=4)
    e_prod = tk.Entry(input_frame, width=30); e_prod.grid(row=1, column=1, padx=6, pady=4)
    
    tk.Label(input_frame, text="Cantidad:", bg="white").grid(row=2, column=0, sticky="w", padx=6, pady=4)
    e_cant = tk.Entry(input_frame, width=10); e_cant.grid(row=2, column=1, sticky="w", padx=6, pady=4)
    
    tk.Label(input_frame, text="Precio Total:", bg="white").grid(row=3, column=0, sticky="w", padx=6, pady=4)
    e_prec = tk.Entry(input_frame, width=10); e_prec.grid(row=3, column=1, sticky="w", padx=6, pady=4)

    def guardar_venta():
        cliente = e_cliente.get().strip(); prod = e_prod.get().strip()
        cant_s = e_cant.get().strip(); prec_s = e_prec.get().strip()

        if cliente == "" or prod == "" or cant_s == "" or prec_s == "":
            messagebox.showwarning("Error", "Completa todos los campos.")
            return

        # Validación simple sin try/except avanzado
        if not cant_s.isdigit() or not prec_s.replace('.', '', 1).isdigit():
             messagebox.showwarning("Error", "Cantidad y Precio deben ser números positivos válidos.")
             return

        # Uso de datetime
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        linea = f"{fecha}|{cliente}|{prod}|{cant_s}|{prec_s}"
        guardar_linea(ARCH_VENTAS, linea)
        
        messagebox.showinfo("Éxito", f"Venta registrada para {cliente}. Total: ${prec_s}")
        e_cliente.delete(0, "end"); e_prod.delete(0, "end"); e_cant.delete(0, "end"); e_prec.delete(0, "end")
        mostrar_ventas()

    tk.Button(frm, text="Registrar Venta", bg="#FF66B3", fg="white", 
              font=("Arial", 12), command=guardar_venta).pack(anchor="w", pady=15)

    tk.Label(frm, text="Historial de Ventas:", font=("Arial", 14, "bold"), bg="white").pack(anchor="w", pady=(10, 5))

    tree = ttk.Treeview(frm, columns=("fecha","cliente","prod","cant","total"), show="headings", height=8)
    tree.heading("fecha", text="Fecha"); tree.heading("cliente", text="Cliente")
    tree.heading("prod", text="Producto"); tree.heading("cant", text="Cant.")
    tree.heading("total", text="Total")
    
    tree.column("fecha", width=160, anchor="w"); tree.column("cant", width=70, anchor="center")
    tree.column("total", width=100, anchor="e")
    
    tree.pack(fill="x", padx=6, pady=6)
    
    ventas = leer_lineas(ARCH_VENTAS)
    for v in ventas:
        partes = v.split("|")
        if len(partes) == 5:
            tree.insert("", "end", values=partes)

## 5) INVENTARIO
def mostrar_inventario():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)
    tk.Label(frm, text="📦 Gestión de Inventario", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(anchor="w", pady=6)
    
    cols = ("prod","stock")
    tree = ttk.Treeview(frm, columns=cols, show="headings", height=10)
    tree.heading("prod", text="Producto"); tree.heading("stock", text="Cantidad en Stock")
    tree.column("stock", width=120, anchor="center")
    tree.pack(padx=6, pady=6, fill="x")
    
    inv = leer_lineas(ARCH_INVENTARIO)
    for it in inv:
        parts = it.split("|")
        if len(parts) >= 2:
            tree.insert("", "end", values=(parts[0], parts[1]))
            
    ops = tk.Frame(frm, bg="white"); ops.pack(pady=10, anchor="w")
    
    tk.Label(ops, text="Producto:", bg="white").grid(row=0,column=0,padx=6, sticky="w")
    e_prod = tk.Entry(ops, width=30); e_prod.grid(row=0,column=1,padx=6)
    tk.Label(ops, text="Stock:", bg="white").grid(row=1,column=0,padx=6, sticky="w")
    e_stock = tk.Entry(ops, width=12); e_stock.grid(row=1,column=1,padx=6, sticky="w")
    
    def actualizar_inventario():
        p = e_prod.get().strip(); s = e_stock.get().strip()
        if p == "" or s == "":
            messagebox.showwarning("Atención", "Llena Producto y Stock.")
            return
        
        # Validación simple de entero
        if not s.isdigit():
            messagebox.showwarning("Atención", "Stock debe ser un número entero positivo.")
            return
        
        inv_lines = leer_lineas(ARCH_INVENTARIO)
        new_inv_lines = []
        for line in inv_lines:
            if not line.startswith(p + "|"):
                new_inv_lines.append(line)
        
        with open(ARCH_INVENTARIO, "w", encoding="utf-8") as f:
            if len(new_inv_lines) > 0:
                f.write("\n".join(new_inv_lines) + "\n")
            f.write(f"{p}|{s}\n")
        
        messagebox.showinfo("Guardado", f"Item '{p}' actualizado/agregado con stock: {s}.")
        e_prod.delete(0,"end"); e_stock.delete(0,"end")
        mostrar_inventario()

    def eliminar_items():
        sel = tree.selection()
        if len(sel) == 0:
            messagebox.showwarning("Atención", "Selecciona item(s) para eliminar.")
            return
        
        items_a_eliminar = []
        for s in sel:
            item_values = tree.item(s)["values"]
            if len(item_values) >= 2:
                items_a_eliminar.append(item_values[0])
        
        actuales = leer_lineas(ARCH_INVENTARIO)
        nuevos = []
        
        for linea in actuales:
            producto_actual = linea.split("|")[0]
            es_item_a_eliminar = False
            for p_del in items_a_eliminar:
                if producto_actual == p_del:
                    es_item_a_eliminar = True
                    break
            
            if es_item_a_eliminar == False:
                 nuevos.append(linea)

        with open(ARCH_INVENTARIO, "w", encoding="utf-8") as f:
            if len(nuevos) > 0:
                f.write("\n".join(nuevos) + "\n")
            else:
                f.write("")

        messagebox.showinfo("Eliminado", f"Se eliminaron {len(items_a_eliminar)} item(s).")
        mostrar_inventario()
        
    def cargar_para_editar():
        sel = tree.selection()
        if len(sel) != 1:
            messagebox.showwarning("Atención", "Selecciona un solo item para editar.")
            return
        item = tree.item(sel[0])["values"]
        e_prod.delete(0,"end"); e_prod.insert(0, item[0])
        e_stock.delete(0,"end"); e_stock.insert(0, item[1])
        messagebox.showinfo("Edición", "Item cargado. Modifica y haz clic en **Actualizar Stock**.")

    tk.Button(ops, text="Actualizar Stock", bg="#FF66B3", fg="white", command=actualizar_inventario).grid(row=0,column=2,padx=8, rowspan=2, sticky="ns")
    tk.Button(ops, text="Cargar para Editar", bg="#FF66B3", fg="white", command=cargar_para_editar).grid(row=0,column=3,padx=8, rowspan=2, sticky="ns")
    tk.Button(ops, text="Eliminar Seleccionado", bg="#FF66B3", fg="white", command=eliminar_items).grid(row=2,column=2,columnspan=2,padx=8, pady=4, sticky="ew")

## 6) PROVEEDORES
def mostrar_proveedores():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)

    header = tk.Frame(frm, bg="white"); header.pack(fill="x", pady=(0, 10))
    tk.Label(header, image=GLOBAL_IMAGES["provedores"], bg="white").pack(side="left", padx=10) 
    tk.Label(header, text="Gestión de Proveedores", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(side="left", padx=6)
    
    tk.Label(frm, text="Nombre del Proveedor:", bg="white").pack(anchor="w", pady=(8,0))
    e_prov = tk.Entry(frm, width=50); e_prov.pack(anchor="w")
    
    tk.Label(frm, text="Producto solicitado:", bg="white").pack(anchor="w", pady=(8,0))
    e_prod = tk.Entry(frm, width=50); e_prod.pack(anchor="w")
    
    tk.Label(frm, text="Cantidad:", bg="white").pack(anchor="w", pady=(8,0))
    e_cant = tk.Entry(frm, width=20); e_cant.pack(anchor="w")
    
    def registrar_pedido():
        prov = e_prov.get().strip(); prod = e_prod.get().strip(); cant = e_cant.get().strip()
        if prov == "" or prod == "" or cant == "":
            messagebox.showwarning("Atención", "Todos los campos son obligatorios.")
            return

        # Validación simple de entero
        if not cant.isdigit():
            messagebox.showwarning("Atención", "Cantidad debe ser un número entero positivo.")
            return

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M") # Uso de datetime
        guardar_linea(ARCH_PROVEEDORES, f"{fecha}|{prov}|{prod}|{cant}")
        messagebox.showinfo("Éxito", f"Pedido a {prov} registrado.")
        e_prov.delete(0,"end"); e_prod.delete(0,"end"); e_cant.delete(0,"end")
        mostrar_proveedores()

    tk.Button(frm, text="Registrar Pedido", bg="#FF66B3", fg="white", command=registrar_pedido).pack(pady=15, anchor="w")

    pedidos = leer_lineas(ARCH_PROVEEDORES)
    tk.Label(frm, text="Últimos Pedidos Registrados:", font=("Arial", 12, "bold"), bg="white").pack(anchor="w", pady=(10, 5))
    listbox = tk.Listbox(frm, width=80, height=5); listbox.pack(anchor="w")
    for p in pedidos[-5:]:
        listbox.insert("end", p)

## 7) HORARIOS (CON INASISTENCIAS) - ORGANIZACIÓN OPTIMIZADA
def mostrar_horarios():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)

    header = tk.Frame(frm, bg="white"); header.pack(fill="x", pady=(0, 10))
    tk.Label(header, image=GLOBAL_IMAGES["reloj"], bg="white").pack(side="left", padx=10) 
    tk.Label(header, text="Registro de Horarios y Faltas", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(side="left", padx=6)
    
    # --- Contenedor para los dos formularios de arriba (Horizontal) ---
    top_frames_container = tk.Frame(frm, bg="white")
    top_frames_container.pack(pady=10, fill="x", anchor="n")

    # =============================================================
    # --- Columna 1: Formulario de Entrada/Salida ---
    # =============================================================
    horario_frame = tk.LabelFrame(top_frames_container, text="Registro de ENTRADA / SALIDA", 
                                  font=("Arial", 12, "bold"), bg="#FFD8E4", padx=15, pady=15)
    horario_frame.grid(row=0, column=0, padx=(0, 20), sticky="n") 

    tk.Label(horario_frame, text="Nombre del Empleado:", bg="#FFD8E4").pack(anchor="w", pady=(8,0))
    e_emp_horario = tk.Entry(horario_frame, width=35); e_emp_horario.pack(anchor="w")
    
    def registrar_entrada_salida(tipo):
        emp = e_emp_horario.get().strip()
        if emp == "":
            messagebox.showwarning("Atención", "Ingresa el nombre del empleado para el registro de horario.")
            return
            
        fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
        guardar_linea(ARCH_HORARIOS, f"{fecha_hora}|{emp}|{tipo}")
        messagebox.showinfo("Éxito", f"{tipo} registrada para {emp}.")
        e_emp_horario.delete(0,"end")
        mostrar_horarios()

    btns = tk.Frame(horario_frame, bg="#FFD8E4"); btns.pack(pady=15, anchor="w")
    tk.Button(btns, text="Registrar ENTRADA", bg="#FF66B3", fg="white", command=lambda: registrar_entrada_salida("ENTRADA")).pack(side="left", padx=(0, 5))
    tk.Button(btns, text="Registrar SALIDA", bg="#FF66B3", fg="white", command=lambda: registrar_entrada_salida("SALIDA")).pack(side="left", padx=(5, 0))

    # =============================================================
    # --- Columna 2: Formulario de Inasistencias (Falta) ---
    # =============================================================
    falta_frame = tk.LabelFrame(top_frames_container, text="Registro de INASISTENCIAS (FALTA)", 
                                font=("Arial", 12, "bold"), bg="#FFEAF2", padx=15, pady=15)
    falta_frame.grid(row=0, column=1, sticky="n") 

    tk.Label(falta_frame, text="Nombre del Empleado (Falta):", bg="#FFEAF2").pack(anchor="w", pady=(8,0))
    e_emp_falta = tk.Entry(falta_frame, width=35); e_emp_falta.pack(anchor="w")
    
    tk.Label(falta_frame, text="Fecha de la falta (YYYY-MM-DD):", bg="#FFEAF2").pack(anchor="w", pady=(8,0))
    e_fecha_falta = tk.Entry(falta_frame, width=20); e_fecha_falta.pack(anchor="w")
    e_fecha_falta.insert(0, datetime.now().strftime("%Y-%m-%d"))

    tk.Label(falta_frame, text="Motivo de la Falta:", bg="#FFEAF2").pack(anchor="w", pady=(8,0))
    t_motivo_falta = tk.Text(falta_frame, width=35, height=3); t_motivo_falta.pack(anchor="w")

    def registrar_falta():
        emp = e_emp_falta.get().strip()
        fecha = e_fecha_falta.get().strip()
        motivo = t_motivo_falta.get("1.0", "end").strip()
        
        if emp == "" or fecha == "" or motivo == "":
            messagebox.showwarning("Atención", "Completa Nombre, Fecha y Motivo de la Falta.")
            return
            
        registro = f"{fecha} 00:00:00|{emp}|FALTA|Motivo: {motivo}" 
        guardar_linea(ARCH_HORARIOS, registro)
        messagebox.showinfo("Falta Registrada", f"Falta registrada para {emp} el {fecha}.")
        e_emp_falta.delete(0,"end"); t_motivo_falta.delete("1.0","end"); 
        e_fecha_falta.delete(0,"end"); e_fecha_falta.insert(0, datetime.now().strftime("%Y-%m-%d"))
        mostrar_horarios()

    tk.Button(falta_frame, text="Registrar FALTA", bg="#CC0066", fg="white", font=("Arial", 12, "bold"), command=registrar_falta).pack(pady=15, anchor="w", fill="x")

    # =============================================================
    # --- Historial de Registros (Abajo, de ancho completo) ---
    # =============================================================
    registros = leer_lineas(ARCH_HORARIOS)
    
    tk.Label(frm, text="Historial Completo de Registros (Horarios y Faltas):", 
             font=("Arial", 14, "bold"), bg="white").pack(anchor="w", pady=(20, 5))
    
    historial_frame = tk.Frame(frm); historial_frame.pack(fill="x", anchor="w", expand=True)

    # Scrollbar para el Listbox
    scrollbar = tk.Scrollbar(historial_frame, orient="vertical")
    
    # Se ajusta el ancho del Listbox para ocupar el espacio
    listbox = tk.Listbox(historial_frame, height=8, yscrollcommand=scrollbar.set) 
    listbox.pack(side="left", fill="x", expand=True)
    
    scrollbar.config(command=listbox.yview)
    scrollbar.pack(side="right", fill="y")

    # Insertar registros
    for r in registros:
        listbox.insert("end", r)

## 8) DESEMPEÑO Y METAS 📈
def mostrar_reportes():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)
    
    tk.Label(frm, text="📈 Reporte de Desempeño y Metas", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(anchor="w", pady=(0, 15))

    input_frame = tk.Frame(frm, bg="#FFD8E4", padx=15, pady=15, bd=1, relief="solid"); input_frame.pack(anchor="w", pady=10)
    
    tk.Label(input_frame, text="Nombre del Empleado:", bg="#FFD8E4").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    e_empleado = tk.Entry(input_frame, width=30); e_empleado.grid(row=0, column=1, sticky="w", padx=5, pady=5)
    
    tk.Label(input_frame, text=f"Ventas Realizadas (Meta: {META_VENTAS_DIARIAS}):", bg="#FFD8E4").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    e_ventas = tk.Entry(input_frame, width=10); e_ventas.grid(row=1, column=1, sticky="w", padx=5, pady=5)
    
    tk.Label(input_frame, text="Fecha del Reporte (YYYY-MM-DD):", bg="#FFD8E4").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    e_fecha = tk.Entry(input_frame, width=15); e_fecha.grid(row=2, column=1, sticky="w", padx=5, pady=5)
    e_fecha.insert(0, datetime.now().strftime("%Y-%m-%d"))

    def guardar_y_calcular_desempeno():
        empleado = e_empleado.get().strip(); ventas_s = e_ventas.get().strip(); fecha_str = e_fecha.get().strip()
        
        if empleado == "" or ventas_s == "" or fecha_str == "":
            messagebox.showwarning("Atención", "Todos los campos son obligatorios.")
            return
        
        # Validación de entero
        if not ventas_s.isdigit() or int(ventas_s) < 0:
            messagebox.showwarning("Error", "Ventas realizadas debe ser un número entero positivo.")
            return

        ventas = int(ventas_s)
        
        porcentaje = min(100, round((ventas / META_VENTAS_DIARIAS) * 100))
        
        if porcentaje >= 100:
            mensaje = "¡EXCELENTE! Meta superada, sigue así. Eres un pilar en Fresita Makeup."
        elif porcentaje >= 75:
            mensaje = "¡Buen trabajo! Cerca de la meta. Un pequeño esfuerzo más te llevará al éxito."
        else:
            mensaje = "Ánimo, revisa estrategias. Hay potencial de mejora. ¡Puedes alcanzar esa meta!"
            
        linea = f"{fecha_str}|{empleado}|{ventas}|{porcentaje}%|{mensaje}"
        guardar_linea(ARCH_REPORTES, linea)
        
        messagebox.showinfo("Reporte Generado", 
                            f"Desempeño de {empleado} el {fecha_str}:\nVentas: {ventas}\nPorcentaje: {porcentaje}%\nMensaje: {mensaje}")
        
        e_empleado.delete(0,"end"); e_ventas.delete(0,"end"); 
        mostrar_reportes()

    tk.Button(frm, text="Generar Reporte de Desempeño", bg="#FF66B3", fg="white", 
              font=("Arial", 12, "bold"), command=guardar_y_calcular_desempeno).pack(pady=15, anchor="w")

    tk.Label(frm, text="Historial de Desempeño (Últimos Registros):", font=("Arial", 14, "bold"), bg="white").pack(anchor="w", pady=(10, 5))
    
    reportes = leer_lineas(ARCH_REPORTES)
    
    tree = ttk.Treeview(frm, columns=("fecha","empleado","ventas","porcentaje","mensaje"), show="headings", height=8)
    tree.heading("fecha", text="Fecha"); tree.heading("empleado", text="Empleado")
    tree.heading("ventas", text="Ventas"); tree.heading("porcentaje", text="% Desempeño")
    tree.heading("mensaje", text="Comentario")
    
    tree.column("fecha", width=100, anchor="w"); tree.column("ventas", width=70, anchor="center")
    tree.column("porcentaje", width=100, anchor="center")
    
    tree.pack(fill="x", padx=6, pady=6)
    
    for r in reportes[-10:]:
        partes = r.split("|")
        if len(partes) == 5:
            tree.insert("", "end", values=partes)

## 9) APOYOS 
def mostrar_apoyos():
    limpiar_contenido()
    frm = tk.Frame(content_frame, bg="white", padx=20, pady=20); frm.pack(fill="both", expand=True)

    header = tk.Frame(frm, bg="white"); header.pack(fill="x", pady=(0, 10))
    tk.Label(header, image=GLOBAL_IMAGES["ayuda"], bg="white").pack(side="left", padx=10) 
    tk.Label(header, text="Apoyos y Recursos", font=("Arial", 18, "bold"), bg="white", fg="#CC0066").pack(side="left", padx=6)
    
    tk.Label(frm, text="✨ Reflexión: Tu Potencial es Ilimitado ✨", font=("Arial", 14, "bold italic"), bg="white", fg="#CC0066").pack(anchor="w", pady=(10, 5))
    reflexion = "Recuerda que emprender es un camino de desafíos y grandes recompensas. La delincuencia juvenil a menudo es el resultado de la falta de oportunidades. Con Fresita Makeup, estás creando tu propia oportunidad y sirviendo de inspiración. Mantente firme en tus valores; tu negocio es una fuerza positiva en la comunidad."
    tk.Label(frm, text=reflexion, bg="white", wraplength=700, justify="left").pack(anchor="w", pady=5)

    tk.Label(frm, text="📞 Números Reales de Ayuda (Delincuencia Juvenil / Violencia):", font=("Arial", 12, "bold"), bg="white").pack(anchor="w", pady=(15, 5))
    
    numeros = ("Emergencias (Policía, Ambulancia, Bomberos): 911\n"
               "Línea de la Vida (Apoyo emocional y prevención): 800 911 2000\n"
               "Denuncia Anónima (Delitos Federales): 088")
    
    tk.Label(frm, text=numeros, bg="white", justify="left").pack(anchor="w")

    mensaje_motivador = "¡Tu talento y esfuerzo son la clave! Confía en ti y en el gran proyecto que estás construyendo. ¡Eres imparable! 🌟"
    def mostrar_motivacion():
        messagebox.showinfo("¡Mensaje de Ánimo!", mensaje_motivador)

    tk.Button(frm, text="⭐ Recibir Mensaje Motivador", bg="#FF66B3", fg="white", 
              font=("Arial", 12, "bold"), command=mostrar_motivacion).pack(pady=20, anchor="w")


# ====================================================================
# *** PUNTO DE ENTRADA ***
# ====================================================================

def inicializar_aplicacion():
    """Configura la ventana principal, carga recursos y lanza el login."""
    global root, frame_login, frame_app, GLOBAL_IMAGES
    
    root = tk.Tk()
    root.title("FRESITA MAKEUP - Acceso")
    root.geometry("1000x650")
    root.config(bg="#FFEAF2")

    # 1. Cargar Imágenes (Asegúrate de tener "Empresa Logo.jpg" y "maquillaje.JPEG" en la misma carpeta)
    for key, path, size in IMG_PATHS:
        GLOBAL_IMAGES[key] = cargar_imagen(path, size)
        
    root.tk_photo_images = GLOBAL_IMAGES 
    
    # 2. Frames principales
    frame_login = tk.Frame(root, bg="#FFEAF2")
    frame_login.place(relwidth=1, relheight=1)
    frame_app = tk.Frame(root, bg="#FFEAF2")  

    # 3. Configurar UI de Login
    setup_login_ui()
    
    root.bind("<Configure>", ajustar_geometria_responsive)
    root.mainloop()

if __name__ == "__main__":
    inicializar_aplicacion()