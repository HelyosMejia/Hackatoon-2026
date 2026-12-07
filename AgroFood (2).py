import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, timedelta


class AgroFoodVisual:
    def __init__(self, root):
        self.root = root
        self.root.title("AgroFood | Seguimiento agrícola")
        self.root.geometry("1180x760")
        self.root.minsize(980, 650)
        self.root.configure(bg="#f3f6f4")

        self.stages = [
            "Recolectado", "Recepción", "Selección y clasificación",
            "Lavado y tratamiento", "Empaquetado", "Almacenamiento",
            "Distribución", "Finalizado"
        ]

        today = date.today()
        self.lots = [
            {
                "code": "TOM-001", "product": "Tomate", "quantity": "250 kg",
                "harvest": today.isoformat(), "stage": "Almacenamiento",
                "estimated": (today + timedelta(days=7)).isoformat(),
                "temperature": "8 °C", "humidity": "82 %", "status": "En seguimiento"
            },
            {
                "code": "FRE-002", "product": "Fresa", "quantity": "120 kg",
                "harvest": (today - timedelta(days=2)).isoformat(), "stage": "Empaquetado",
                "estimated": (today + timedelta(days=3)).isoformat(),
                "temperature": "4 °C", "humidity": "90 %", "status": "Revisión próxima"
            },
            {
                "code": "AGU-003", "product": "Aguacate", "quantity": "500 kg",
                "harvest": (today - timedelta(days=1)).isoformat(), "stage": "Recepción",
                "estimated": (today + timedelta(days=9)).isoformat(),
                "temperature": "10 °C", "humidity": "75 %", "status": "En seguimiento"
            },
        ]

        self.setup_style()
        self.build_header()
        self.build_navigation()
        self.build_pages()
        self.show_page("Panel general")
        self.refresh_all()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=30, font=("Segoe UI", 9),
                        background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"),
                        background="#e8efea")
        style.configure("TCombobox", padding=6)
        style.configure("TEntry", padding=7)
        style.configure("TButton", padding=8, font=("Segoe UI", 9))
        style.configure("Primary.TButton", background="#237a50",
                        foreground="white", font=("Segoe UI", 9, "bold"))
        style.map("Primary.TButton",
                  background=[("active", "#195d3c")],
                  foreground=[("active", "white")])

    def build_header(self):
        header = tk.Frame(self.root, bg="#174d35", height=82)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(header, text="🌱  AgroFood", bg="#174d35", fg="white",
                 font=("Segoe UI", 22, "bold")).pack(anchor="w", padx=25, pady=(12, 0))
        tk.Label(header, text="Sistema visual de seguimiento agrícola",
                 bg="#174d35", fg="#d8eee0",
                 font=("Segoe UI", 10)).pack(anchor="w", padx=28)

    def build_navigation(self):
        nav = tk.Frame(self.root, bg="#e5eee8", width=205)
        nav.pack(side="left", fill="y")
        nav.pack_propagate(False)

        tk.Label(nav, text="MENÚ PRINCIPAL", bg="#e5eee8", fg="#587064",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=18, pady=(24, 12))

        self.nav_buttons = {}
        items = [
            ("Panel general", " Panel general"),
            ("Registrar lote", " Registrar lote"),
            ("Proceso agrícola", "Proceso agrícola"),
            ("Monitoreo", "Monitoreo"),
            ("Vida útil", "Vida útil"),
        ]
        for key, label in items:
            btn = tk.Button(
                nav, text=label, anchor="w", relief="flat",
                bg="#e5eee8", fg="#263c30",
                activebackground="#cfe2d5", activeforeground="#174d35",
                font=("Segoe UI", 10), padx=18, pady=13,
                command=lambda page=key: self.show_page(page)
            )
            btn.pack(fill="x", padx=9, pady=2)
            self.nav_buttons[key] = btn

    def build_pages(self):
        self.content = tk.Frame(self.root, bg="#f3f6f4")
        self.content.pack(side="left", fill="both", expand=True)

        self.pages = {}
        for name in ["Panel general", "Registrar lote", "Proceso agrícola",
                     "Monitoreo", "Vida útil"]:
            page = tk.Frame(self.content, bg="#f3f6f4")
            self.pages[name] = page

        self.build_dashboard()
        self.build_register()
        self.build_process()
        self.build_monitor()
        self.build_shelf_life()

    def page_title(self, parent, title, subtitle):
        tk.Label(parent, text=title, bg="#f3f6f4", fg="#183b2b",
                 font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=25, pady=(22, 2))
        tk.Label(parent, text=subtitle, bg="#f3f6f4", fg="#68776e",
                 font=("Segoe UI", 9)).pack(anchor="w", padx=27, pady=(0, 18))

    def card(self, parent, title, value, color):
        box = tk.Frame(parent, bg="white", highlightthickness=1,
                       highlightbackground="#e1e8e3")
        tk.Label(box, text=title, bg="white", fg="#68776e",
                 font=("Segoe UI", 9)).pack(anchor="w", padx=16, pady=(14, 3))
        value_label = tk.Label(box, text=value, bg="white", fg=color,
                               font=("Segoe UI", 21, "bold"))
        value_label.pack(anchor="w", padx=16, pady=(0, 14))
        return box, value_label

    def build_dashboard(self):
        p = self.pages["Panel general"]
        self.page_title(p, "Panel general", "Resumen del estado de los productos agrícolas registrados.")

        cards = tk.Frame(p, bg="#f3f6f4")
        cards.pack(fill="x", padx=25, pady=(0, 18))
        self.card_values = []
        for title, value, color in [
            ("LOTES REGISTRADOS", "0", "#237a50"),
            ("EN SEGUIMIENTO", "0", "#237a50"),
            ("REVISIÓN PRÓXIMA", "0", "#b7791f"),
            ("FECHA SUPERADA", "0", "#b42318"),
        ]:
            box, label = self.card(cards, title, value, color)
            box.pack(side="left", fill="x", expand=True, padx=(0, 10))
            self.card_values.append(label)

        panel = tk.Frame(p, bg="white", highlightthickness=1,
                         highlightbackground="#e1e8e3")
        panel.pack(fill="both", expand=True, padx=25, pady=(0, 18))
        tk.Label(panel, text="Lotes agrícolas", bg="white", fg="#183b2b",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=15, pady=13)

        cols = ("code", "product", "quantity", "harvest", "stage", "estimated", "status")
        self.lot_tree = ttk.Treeview(panel, columns=cols, show="headings")
        titles = ["Código", "Producto", "Cantidad", "Recolección",
                  "Etapa actual", "Fecha estimada", "Estado"]
        widths = [95, 100, 95, 105, 190, 110, 125]
        for col, title, width in zip(cols, titles, widths):
            self.lot_tree.heading(col, text=title)
            self.lot_tree.column(col, width=width, anchor="center")
        self.lot_tree.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.lot_tree.tag_configure("good", foreground="#237a50")
        self.lot_tree.tag_configure("warning", foreground="#a56812")
        self.lot_tree.tag_configure("danger", foreground="#b42318")

    def build_register(self):
        p = self.pages["Registrar lote"]
        self.page_title(p, "Registrar producto", "Captura los datos básicos de una nueva cosecha.")
        form = tk.Frame(p, bg="white", highlightthickness=1,
                        highlightbackground="#e1e8e3")
        form.pack(fill="x", padx=25, pady=5)
        form.columnconfigure(1, weight=1)
        form.columnconfigure(3, weight=1)

        self.reg = {
            "code": tk.StringVar(),
            "product": tk.StringVar(value="Tomate"),
            "quantity": tk.StringVar(),
            "unit": tk.StringVar(value="kg"),
            "harvest": tk.StringVar(value=date.today().isoformat()),
            "days": tk.StringVar(value="7"),
            "notes": tk.StringVar(),
        }
        self.add_form_field(form, "Código del lote", self.reg["code"], 0, 0)
        self.add_form_combo(form, "Producto", self.reg["product"],
                            ["Tomate", "Aguacate", "Fresa", "Lechuga",
                             "Mango", "Manzana", "Papa", "Pepino", "Chile", "Otro"], 0, 2)
        self.add_form_field(form, "Cantidad", self.reg["quantity"], 1, 0)
        self.add_form_combo(form, "Unidad", self.reg["unit"],
                            ["kg", "g", "cajas", "piezas", "toneladas"], 1, 2)
        self.add_form_field(form, "Fecha de recolección", self.reg["harvest"], 2, 0)
        self.add_form_field(form, "Vida útil estimada (días)", self.reg["days"], 2, 2)
        self.add_form_field(form, "Notas", self.reg["notes"], 3, 0, span=3)

        ttk.Button(p, text="Guardar lote", style="Primary.TButton",
                   command=self.save_lot).pack(anchor="w", padx=25, pady=18)
        tk.Label(p, text="Ejemplo de código: TOM-2026-001",
                 bg="#f3f6f4", fg="#68776e").pack(anchor="w", padx=27)

    def build_process(self):
        p = self.pages["Proceso agrícola"]
        self.page_title(p, "Proceso agrícola", "Actualiza la etapa en la que se encuentra cada lote.")
        form = tk.Frame(p, bg="white", highlightthickness=1,
                        highlightbackground="#e1e8e3")
        form.pack(fill="x", padx=25, pady=5)
        self.proc_code = tk.StringVar()
        self.proc_stage = tk.StringVar(value=self.stages[1])
        self.proc_date = tk.StringVar(value=date.today().isoformat())
        self.proc_note = tk.StringVar()
        self.add_form_combo(form, "Seleccionar lote", self.proc_code, [], 0, 0, width=28)
        self.proc_combo = form.winfo_children()[-1]
        self.add_form_combo(form, "Nueva etapa", self.proc_stage, self.stages, 0, 2, width=30)
        self.add_form_field(form, "Fecha del movimiento", self.proc_date, 1, 0)
        self.add_form_field(form, "Observaciones", self.proc_note, 1, 2)
        ttk.Button(p, text="Actualizar etapa", style="Primary.TButton",
                   command=self.update_stage).pack(anchor="w", padx=25, pady=16)

        tk.Label(p, text="Etapas del proceso", bg="#f3f6f4", fg="#183b2b",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=25, pady=(12, 8))
        self.stage_list = tk.Frame(p, bg="#f3f6f4")
        self.stage_list.pack(fill="x", padx=25)

    def build_monitor(self):
        p = self.pages["Monitoreo"]
        self.page_title(p, "Monitoreo ambiental", "Vista demostrativa de las condiciones de almacenamiento.")
        cards = tk.Frame(p, bg="#f3f6f4")
        cards.pack(fill="x", padx=25)
        for title, value, color in [
            ("TEMPERATURA", "8 °C", "#237a50"),
            ("HUMEDAD RELATIVA", "82 %", "#2875a7"),
            ("CONDICIÓN", "Estable", "#237a50"),
        ]:
            box, _ = self.card(cards, title, value, color)
            box.pack(side="left", fill="x", expand=True, padx=(0, 10))

        note = tk.Frame(p, bg="white", highlightthickness=1,
                        highlightbackground="#e1e8e3")
        note.pack(fill="x", padx=25, pady=22)
        tk.Label(note, text="Información del monitoreo", bg="white",
                 fg="#183b2b", font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=16, pady=(14, 5))
        tk.Label(note, text="Solo es visual ni le pique",
                 bg="white", fg="#68776e", wraplength=750, justify="left").pack(anchor="w", padx=16, pady=(0, 16))

    def build_shelf_life(self):
        p = self.pages["Vida útil"]
        self.page_title(p, "Vida útil estimada", "Consulta la fecha orientativa de consumo preferencial de cada lote.")
        panel = tk.Frame(p, bg="white", highlightthickness=1,
                         highlightbackground="#e1e8e3")
        panel.pack(fill="both", expand=True, padx=25, pady=5)
        cols = ("code", "product", "harvest", "days", "estimated", "remaining")
        self.life_tree = ttk.Treeview(panel, columns=cols, show="headings")
        titles = ["Lote", "Producto", "Recolección", "Vida útil (días)",
                  "Fecha estimada", "Días restantes"]
        for col, title in zip(cols, titles):
            self.life_tree.heading(col, text=title)
            self.life_tree.column(col, width=140, anchor="center")
        self.life_tree.pack(fill="both", expand=True, padx=12, pady=12)
        tk.Label(p, text="La vida útil depende de la variedad, madurez, empaque y condiciones reales de conservación.",
                 bg="#f3f6f4", fg="#68776e", wraplength=850).pack(anchor="w", padx=27, pady=12)

    def add_form_field(self, parent, label, variable, row, col, span=1):
        tk.Label(parent, text=label, bg="white", fg="#405348",
                 font=("Segoe UI", 9, "bold")).grid(
            row=row, column=col, sticky="w", padx=16, pady=12
        )
        entry = ttk.Entry(parent, textvariable=variable, width=27)
        entry.grid(row=row, column=col + 1, columnspan=span,
                   sticky="ew", padx=16, pady=12)

    def add_form_combo(self, parent, label, variable, values, row, col, width=25):
        tk.Label(parent, text=label, bg="white", fg="#405348",
                 font=("Segoe UI", 9, "bold")).grid(
            row=row, column=col, sticky="w", padx=16, pady=12
        )
        combo = ttk.Combobox(parent, textvariable=variable, values=values,
                             state="readonly", width=width)
        combo.grid(row=row, column=col + 1, sticky="ew", padx=16, pady=12)
        return combo

    def show_page(self, name):
        for page in self.pages.values():
            page.pack_forget()
        self.pages[name].pack(fill="both", expand=True)
        for key, button in self.nav_buttons.items():
            button.configure(
                bg="#cfe2d5" if key == name else "#e5eee8",
                fg="#174d35" if key == name else "#263c30"
            )

    def save_lot(self):
        try:
            code = self.reg["code"].get().strip()
            product = self.reg["product"].get().strip()
            quantity = float(self.reg["quantity"].get())
            days = int(self.reg["days"].get())
            harvest = date.fromisoformat(self.reg["harvest"].get().strip())
            unit = self.reg["unit"].get()

            if not code or not product:
                raise ValueError("Ingresa el código y selecciona un producto.")
            if any(lot["code"].lower() == code.lower() for lot in self.lots):
                raise ValueError("Ese código de lote ya existe.")
            if quantity <= 0 or days <= 0:
                raise ValueError("La cantidad y los días deben ser mayores que cero.")
            if not quantity < float("inf"):
                raise ValueError("La cantidad no es válida.")

            estimated = harvest + timedelta(days=days)
            self.lots.append({
                "code": code, "product": product,
                "quantity": f"{quantity:g} {unit}",
                "harvest": harvest.isoformat(),
                "stage": self.stages[0],
                "estimated": estimated.isoformat(),
                "temperature": "Sin dato", "humidity": "Sin dato",
                "status": "En seguimiento"
            })
            self.refresh_all()
            messagebox.showinfo("AgroFood", f"Lote {code} agregado correctamente.")
            for variable in self.reg.values():
                variable.set("")
            self.reg["product"].set("Tomate")
            self.reg["unit"].set("kg")
            self.reg["harvest"].set(date.today().isoformat())
            self.reg["days"].set("7")
        except (ValueError, OverflowError):
            messagebox.showerror("Datos incorrectos",
                                 "Revisa los datos. Usa una fecha AAAA-MM-DD, una cantidad válida y días mayores que cero.")

    def update_stage(self):
        code = self.proc_code.get()
        lot = next((item for item in self.lots if item["code"] == code), None)
        if not lot:
            messagebox.showwarning("AgroFood", "Selecciona un lote.")
            return
        if self.proc_stage.get() not in self.stages:
            messagebox.showwarning("AgroFood", "Selecciona una etapa válida.")
            return
        try:
            movement = date.fromisoformat(self.proc_date.get().strip())
            if movement < date.fromisoformat(lot["harvest"]):
                raise ValueError
        except ValueError:
            messagebox.showerror("Fecha incorrecta",
                                 "La fecha debe ser válida y no anterior a la recolección.")
            return

        lot["stage"] = self.proc_stage.get()
        self.refresh_all()
        self.render_stage_list()
        messagebox.showinfo("AgroFood", f"Etapa de {code} actualizada.")

    def render_stage_list(self):
        for child in self.stage_list.winfo_children():
            child.destroy()
        code = self.proc_code.get()
        lot = next((item for item in self.lots if item["code"] == code), None)
        current = self.stages.index(lot["stage"]) if lot else 0
        for index, stage in enumerate(self.stages):
            active = index <= current
            row = tk.Frame(self.stage_list, bg="#e2f0e6" if active else "white",
                           highlightthickness=1, highlightbackground="#dce5df")
            row.pack(fill="x", pady=3)
            tk.Label(row, text="●" if active else "○",
                     bg=row["bg"], fg="#237a50" if active else "#9aa69e",
                     font=("Segoe UI", 12, "bold")).pack(side="left", padx=12, pady=7)
            tk.Label(row, text=stage, bg=row["bg"], fg="#263c30",
                     font=("Segoe UI", 9)).pack(side="left", pady=7)

    def refresh_all(self):
        today = date.today()
        for item in self.lot_tree.get_children():
            self.lot_tree.delete(item)
        for item in self.life_tree.get_children():
            self.life_tree.delete(item)

        counts = {"good": 0, "warning": 0, "danger": 0}
        for lot in self.lots:
            remaining = (date.fromisoformat(lot["estimated"]) - today).days
            if remaining < 0:
                status, tag = "Fecha superada", "danger"
            elif remaining <= 2:
                status, tag = "Revisión próxima", "warning"
            else:
                status, tag = "En seguimiento", "good"
            counts[tag] += 1
            lot["status"] = status
            self.lot_tree.insert("", "end", values=(
                lot["code"], lot["product"], lot["quantity"],
                lot["harvest"], lot["stage"], lot["estimated"], status
            ), tags=(tag,))
            days = (date.fromisoformat(lot["estimated"]) -
                    date.fromisoformat(lot["harvest"])).days
            self.life_tree.insert("", "end", values=(
                lot["code"], lot["product"], lot["harvest"],
                days, lot["estimated"], remaining
            ))

        self.card_values[0].configure(text=str(len(self.lots)))
        self.card_values[1].configure(text=str(counts["good"]))
        self.card_values[2].configure(text=str(counts["warning"]))
        self.card_values[3].configure(text=str(counts["danger"]))

        codes = [lot["code"] for lot in self.lots]
        self.proc_combo.configure(values=codes)
        if codes and self.proc_code.get() not in codes:
            self.proc_code.set(codes[0])
        self.render_stage_list()


if __name__ == "__main__":
    root = tk.Tk()
    app = AgroTrackVisual(root)
    root.mainloop()
