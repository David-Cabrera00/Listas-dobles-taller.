import tkinter as tk
from tkinter import ttk, messagebox

from metro_station import MetroStation
from tourist_metro_line import TouristMetroLine


class MetroRouteApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Ruta de Metro Turístico - Listas Dobles")
        self.root.geometry("1280x760")
        self.root.minsize(1140, 700)
        self.root.configure(bg="#eef3f8")

        self.metro_line = TouristMetroLine("Línea Patrimonial")

        self._configure_style()

        self.container = ttk.Frame(self.root, style="App.TFrame", padding=14)
        self.container.pack(fill="both", expand=True)

        self._build_header()
        self._build_main_layout()
        self.refresh_view()

    def _configure_style(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("App.TFrame", background="#eef3f8")
        style.configure(
            "Header.TFrame",
            background="#1f4e79"
        )
        style.configure(
            "HeaderTitle.TLabel",
            background="#1f4e79",
            foreground="white",
            font=("Segoe UI", 18, "bold")
        )
        style.configure(
            "HeaderSubtitle.TLabel",
            background="#1f4e79",
            foreground="#dce8f5",
            font=("Segoe UI", 10)
        )

        style.configure(
            "Card.TLabelframe",
            background="#ffffff",
            borderwidth=1,
            relief="solid"
        )
        style.configure(
            "Card.TLabelframe.Label",
            background="#ffffff",
            foreground="#1f3b57",
            font=("Segoe UI", 11, "bold")
        )

        style.configure(
            "Card.TFrame",
            background="#ffffff"
        )

        style.configure(
            "SectionTitle.TLabel",
            background="#ffffff",
            foreground="#1f3b57",
            font=("Segoe UI", 11, "bold")
        )
        style.configure(
            "Body.TLabel",
            background="#ffffff",
            foreground="#2f2f2f",
            font=("Segoe UI", 10)
        )
        style.configure(
            "Stats.TLabel",
            background="#e8f1fb",
            foreground="#16324f",
            font=("Segoe UI", 10, "bold"),
            padding=10
        )

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(10, 8),
            background="#2f6fad",
            foreground="white",
            borderwidth=0
        )
        style.map(
            "Primary.TButton",
            background=[("active", "#245986")]
        )

        style.configure(
            "Secondary.TButton",
            font=("Segoe UI", 10),
            padding=(10, 8),
            background="#dbe7f3",
            foreground="#1f3b57",
            borderwidth=0
        )
        style.map(
            "Secondary.TButton",
            background=[("active", "#c8d9ea")]
        )

        style.configure(
            "TEntry",
            padding=6
        )
        style.configure(
            "TSpinbox",
            padding=6
        )

    def _build_header(self) -> None:
        header = ttk.Frame(self.container, style="Header.TFrame", padding=(18, 16))
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))

        ttk.Label(
            header,
            text="Sistema de Gestión de Ruta de Metro Turístico",
            style="HeaderTitle.TLabel"
        ).grid(row=0, column=0, sticky="w")

        header.columnconfigure(0, weight=1)

    def _build_main_layout(self) -> None:
        left_panel = ttk.Frame(self.container, style="App.TFrame")
        left_panel.grid(row=1, column=0, sticky="nsew", padx=(0, 8))

        right_panel = ttk.Frame(self.container, style="App.TFrame")
        right_panel.grid(row=1, column=1, sticky="nsew", padx=(8, 0))

        self.container.columnconfigure(0, weight=1)
        self.container.columnconfigure(1, weight=2)
        self.container.rowconfigure(1, weight=1)

        self._build_form_panel(left_panel)
        self._build_action_panel(left_panel)
        self._build_visual_panel(right_panel)

        left_panel.columnconfigure(0, weight=1)
        left_panel.rowconfigure(0, weight=1)
        left_panel.rowconfigure(1, weight=0)

        right_panel.columnconfigure(0, weight=1)
        right_panel.rowconfigure(0, weight=1)

    def _build_form_panel(self, parent: ttk.Frame) -> None:
        form_panel = ttk.LabelFrame(
            parent,
            text="Registro de estación",
            style="Card.TLabelframe",
            padding=14
        )
        form_panel.grid(row=0, column=0, sticky="nsew", pady=(0, 10))

        labels = [
            "Código:",
            "Nombre de la estación:",
            "Distrito o sector:",
            "Lugar turístico cercano:",
            "Minutos desde la anterior:",
            "Insertar después del código:"
        ]

        for row_index, label_text in enumerate(labels):
            ttk.Label(form_panel, text=label_text, style="Body.TLabel").grid(
                row=row_index, column=0, sticky="w", pady=6, padx=(0, 10)
            )

        self.station_code_entry = ttk.Entry(form_panel, width=32)
        self.station_name_entry = ttk.Entry(form_panel, width=32)
        self.district_entry = ttk.Entry(form_panel, width=32)
        self.landmark_entry = ttk.Entry(form_panel, width=32)
        self.travel_minutes_spinbox = ttk.Spinbox(form_panel, from_=0, to=60, width=30)
        self.reference_code_entry = ttk.Entry(form_panel, width=32)

        self.travel_minutes_spinbox.set("5")

        self.station_code_entry.grid(row=0, column=1, sticky="ew", pady=6)
        self.station_name_entry.grid(row=1, column=1, sticky="ew", pady=6)
        self.district_entry.grid(row=2, column=1, sticky="ew", pady=6)
        self.landmark_entry.grid(row=3, column=1, sticky="ew", pady=6)
        self.travel_minutes_spinbox.grid(row=4, column=1, sticky="ew", pady=6)
        self.reference_code_entry.grid(row=5, column=1, sticky="ew", pady=6)

        form_panel.columnconfigure(1, weight=1)

    def _build_action_panel(self, parent: ttk.Frame) -> None:
        action_panel = ttk.LabelFrame(
            parent,
            text="Operaciones de la línea",
            style="Card.TLabelframe",
            padding=14
        )
        action_panel.grid(row=1, column=0, sticky="ew")

        ttk.Button(
            action_panel,
            text="Agregar al inicio",
            style="Primary.TButton",
            command=self.add_station_to_start
        ).grid(row=0, column=0, sticky="ew", padx=5, pady=5)

        ttk.Button(
            action_panel,
            text="Agregar al final",
            style="Primary.TButton",
            command=self.add_station_to_end
        ).grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        ttk.Button(
            action_panel,
            text="Insertar después",
            style="Secondary.TButton",
            command=self.insert_station_after
        ).grid(row=1, column=0, sticky="ew", padx=5, pady=5)

        ttk.Button(
            action_panel,
            text="Eliminar estación",
            style="Secondary.TButton",
            command=self.remove_station
        ).grid(row=1, column=1, sticky="ew", padx=5, pady=5)

        ttk.Button(
            action_panel,
            text="Ir a la siguiente",
            style="Primary.TButton",
            command=self.move_to_next_station
        ).grid(row=2, column=0, sticky="ew", padx=5, pady=5)

        ttk.Button(
            action_panel,
            text="Ir a la anterior",
            style="Primary.TButton",
            command=self.move_to_previous_station
        ).grid(row=2, column=1, sticky="ew", padx=5, pady=5)

        ttk.Button(
            action_panel,
            text="Cargar ejemplo",
            style="Secondary.TButton",
            command=self.load_demo_route
        ).grid(row=3, column=0, sticky="ew", padx=5, pady=5)

        ttk.Button(
            action_panel,
            text="Limpiar línea",
            style="Secondary.TButton",
            command=self.clear_line
        ).grid(row=3, column=1, sticky="ew", padx=5, pady=5)

        action_panel.columnconfigure(0, weight=1)
        action_panel.columnconfigure(1, weight=1)

    def _build_visual_panel(self, parent: ttk.Frame) -> None:
        visual_panel = ttk.LabelFrame(
            parent,
            text="Visualización de la ruta",
            style="Card.TLabelframe",
            padding=14
        )
        visual_panel.grid(row=0, column=0, sticky="nsew")

        current_card = ttk.Frame(visual_panel, style="Card.TFrame")
        current_card.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))

        ttk.Label(
            current_card,
            text="Estación actual",
            style="SectionTitle.TLabel"
        ).grid(row=0, column=0, sticky="w", pady=(0, 6))

        self.current_station_text = self._create_text_area(current_card, height=8)
        self.current_station_text["widget"].grid(row=1, column=0, sticky="nsew")
        self.current_station_text["scrollbar"].grid(row=1, column=1, sticky="ns")

        current_card.columnconfigure(0, weight=1)
        current_card.rowconfigure(1, weight=1)

        ttk.Label(
            visual_panel,
            text="Recorrido hacia adelante",
            style="SectionTitle.TLabel"
        ).grid(row=1, column=0, sticky="w", pady=(0, 6))

        ttk.Label(
            visual_panel,
            text="Recorrido hacia atrás",
            style="SectionTitle.TLabel"
        ).grid(row=1, column=1, sticky="w", pady=(0, 6))

        self.forward_route_text = self._create_text_area(visual_panel, height=19)
        self.forward_route_text["widget"].grid(row=2, column=0, sticky="nsew", padx=(0, 8))
        self.forward_route_text["scrollbar"].grid(row=2, column=0, sticky="nse")

        self.backward_route_text = self._create_text_area(visual_panel, height=19)
        self.backward_route_text["widget"].grid(row=2, column=1, sticky="nsew", padx=(8, 0))
        self.backward_route_text["scrollbar"].grid(row=2, column=1, sticky="nse")

        self.statistics_label = ttk.Label(
            visual_panel,
            text="Estadísticas",
            style="Stats.TLabel",
            anchor="w",
            justify="left"
        )
        self.statistics_label.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 0))

        visual_panel.columnconfigure(0, weight=1)
        visual_panel.columnconfigure(1, weight=1)
        visual_panel.rowconfigure(2, weight=1)

    def _create_text_area(self, parent: ttk.Frame, height: int) -> dict:
        text_widget = tk.Text(
            parent,
            height=height,
            wrap="word",
            font=("Consolas", 10),
            bg="#f8fbff",
            fg="#1e2a35",
            bd=1,
            relief="solid",
            padx=10,
            pady=8
        )

        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)

        return {"widget": text_widget, "scrollbar": scrollbar}

    def build_station_from_form(self) -> MetroStation:
        station_code = self.station_code_entry.get().strip()
        station_name = self.station_name_entry.get().strip()
        district = self.district_entry.get().strip()
        nearby_landmark = self.landmark_entry.get().strip()
        travel_minutes = self.travel_minutes_spinbox.get().strip()

        if not station_code or not station_name or not district or not nearby_landmark:
            raise ValueError("Todos los campos de la estación son obligatorios.")

        if not travel_minutes.isdigit():
            raise ValueError("Los minutos deben ser un número entero.")

        travel_minutes_value = int(travel_minutes)
        if travel_minutes_value < 0:
            raise ValueError("Los minutos no pueden ser negativos.")

        return MetroStation(
            station_code,
            station_name,
            district,
            nearby_landmark,
            travel_minutes_value
        )

    def clear_form(self) -> None:
        self.station_code_entry.delete(0, tk.END)
        self.station_name_entry.delete(0, tk.END)
        self.district_entry.delete(0, tk.END)
        self.landmark_entry.delete(0, tk.END)
        self.reference_code_entry.delete(0, tk.END)
        self.travel_minutes_spinbox.set("5")

    def add_station_to_start(self) -> None:
        try:
            station = self.build_station_from_form()
            self.metro_line.add_station_to_start(station)
            self.refresh_view()
            self.clear_form()
            messagebox.showinfo("Éxito", "La estación fue agregada al inicio.")
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def add_station_to_end(self) -> None:
        try:
            station = self.build_station_from_form()
            self.metro_line.add_station_to_end(station)
            self.refresh_view()
            self.clear_form()
            messagebox.showinfo("Éxito", "La estación fue agregada al final.")
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def insert_station_after(self) -> None:
        try:
            reference_code = self.reference_code_entry.get().strip()
            if not reference_code:
                raise ValueError("Debes indicar el código de referencia.")

            station = self.build_station_from_form()
            self.metro_line.insert_station_after(reference_code, station)
            self.refresh_view()
            self.clear_form()
            messagebox.showinfo("Éxito", "La estación fue insertada correctamente.")
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def remove_station(self) -> None:
        try:
            station_code = self.station_code_entry.get().strip()
            if not station_code:
                raise ValueError("Escribe el código de la estación que deseas eliminar.")

            removed_station = self.metro_line.remove_station(station_code)
            self.refresh_view()
            self.clear_form()
            messagebox.showinfo("Eliminada", f"Se eliminó la estación {removed_station.station_code}.")
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def move_to_next_station(self) -> None:
        moved_station = self.metro_line.move_to_next_station()
        self.refresh_view()

        if moved_station:
            messagebox.showinfo("Recorrido", "Se avanzó a la siguiente estación.")
        else:
            messagebox.showwarning("Aviso", "No existe una estación siguiente.")

    def move_to_previous_station(self) -> None:
        moved_station = self.metro_line.move_to_previous_station()
        self.refresh_view()

        if moved_station:
            messagebox.showinfo("Recorrido", "Se retrocedió a la estación anterior.")
        else:
            messagebox.showwarning("Aviso", "No existe una estación anterior.")

    def load_demo_route(self) -> None:
        self.metro_line.clear_line()

        sample_stations = [
            MetroStation("M01", "Plaza Central", "Centro", "Catedral Histórica", 0),
            MetroStation("M02", "Avenida Arte", "Distrito Cultural", "Museo Metropolitano", 4),
            MetroStation("M03", "Jardines Del Río", "Zona Verde", "Malecón Turístico", 6),
            MetroStation("M04", "Mirador Solar", "Zona Alta", "Mirador Panorámico", 5),
            MetroStation("M05", "Puerto Antiguo", "Sector Colonial", "Mercado Artesanal", 7),
        ]

        for station in sample_stations:
            self.metro_line.add_station_to_end(station)

        self.refresh_view()
        messagebox.showinfo("Ejemplo", "Se cargó una ruta turística de ejemplo.")

    def clear_line(self) -> None:
        self.metro_line.clear_line()
        self.refresh_view()
        messagebox.showinfo("Línea", "La línea fue limpiada correctamente.")

    def _update_text_widget(self, text_widget: tk.Text, content: str) -> None:
        text_widget.config(state="normal")
        text_widget.delete("1.0", tk.END)
        text_widget.insert(tk.END, content)
        text_widget.config(state="disabled")

    def refresh_view(self) -> None:
        current_widget = self.current_station_text["widget"]
        forward_widget = self.forward_route_text["widget"]
        backward_widget = self.backward_route_text["widget"]

        self._update_text_widget(
            current_widget,
            self.metro_line.get_current_station_details()
        )

        forward_route = self.metro_line.get_forward_route()
        backward_route = self.metro_line.get_backward_route()

        forward_content = "\n\n".join(forward_route) if forward_route else "No hay estaciones registradas."
        backward_content = "\n\n".join(backward_route) if backward_route else "No hay estaciones registradas."

        self._update_text_widget(forward_widget, forward_content)
        self._update_text_widget(backward_widget, backward_content)

        statistics_text = (
            f"Total de estaciones: {self.metro_line.total_stations()}    "
            f"Tiempo total de recorrido: {self.metro_line.total_travel_minutes()} min    "
            f"Promedio por tramo: {self.metro_line.average_segment_minutes():.2f} min"
        )
        self.statistics_label.config(text=statistics_text)