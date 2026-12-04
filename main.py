from dataclasses import dataclass
from pathlib import Path
from tkinter import ttk, messagebox
from typing import Optional
import json
import random
import tkinter as tk

SIZE = 25
CELL = 27
MARGIN = 18
SAVE_FILE = Path.home() / ".crossword_forge_save.json"

WORDS = [
    ("ALGORITHM", "A step-by-step procedure for solving a problem"),
    ("VARIABLE", "A named place to store a value"),
    ("FUNCTION", "A reusable block of code"),
    ("COMPILER", "A tool that translates source code"),
    ("DATABASE", "An organized collection of information"),
    ("NETWORK", "Connected computers that exchange data"),
    ("PYTHON", "A popular programming language named after a comedy group"),
    ("JAVASCRIPT", "The language commonly used to make web pages interactive"),
    ("INTEGER", "A whole number"),
    ("BOOLEAN", "A data type with true and false values"),
    ("RECURSION", "When a function calls itself"),
    ("DEBUG", "Find and fix errors in a program"),
    ("BINARY", "A number system using only zero and one"),
    ("PIXEL", "The smallest addressable element of a digital image"),
    ("ROBOT", "A machine that can carry out tasks automatically"),
    ("SENSOR", "A device that detects changes in its environment"),
    ("CIRCUIT", "A closed path through which electricity can flow"),
    ("MEMORY", "A computer component used to store data"),
    ("PROCESSOR", "The component that executes instructions"),
    ("VARIABLES", "Named storage locations in a program"),
    ("ITERATION", "Repeating a process or set of instructions"),
    ("ENCRYPTION", "The process of encoding information"),
    ("FIREWALL", "A system that filters network traffic"),
    ("INTERNET", "A global network of connected networks"),
    ("WEBSITE", "A collection of pages available on the web"),
    ("BROWSER", "An application used to view websites"),
    ("OPERATING", "Word that often comes before system"),
    ("SYSTEM", "A set of connected parts working together"),
    ("QUANTUM", "Related to the smallest scales of physics"),
    ("GRAVITY", "The attraction between masses"),
    ("ENERGY", "The capacity to do work"),
    ("VELOCITY", "Speed in a particular direction"),
    ("NEURON", "A nerve cell that transmits information"),
    ("GALAXY", "A huge system of stars, gas, and dust"),
    ("ORBIT", "The curved path of an object around another"),
    ("TELESCOPE", "An instrument used to observe distant objects"),
    ("MOLECULE", "Two or more atoms bonded together"),
    ("OXYGEN", "An element essential for human respiration"),
    ("ECOSYSTEM", "A community of organisms and their environment"),
    ("PHOTOSYNTHESIS", "The process plants use to convert light into chemical energy"),
    ("FRACTION", "A number representing part of a whole"),
    ("GEOMETRY", "The branch of mathematics concerned with shapes"),
    ("EQUATION", "A statement that two expressions are equal"),
    ("MATRIX", "A rectangular arrangement of numbers"),
    ("THEOREM", "A statement proved using logical reasoning"),
    ("SYMMETRY", "A balanced arrangement of matching parts"),
    ("PARABOLA", "The U-shaped curve of a quadratic function"),
    ("CALCULUS", "The mathematics of change and accumulation"),
    ("VECTOR", "A quantity with magnitude and direction"),
    ("STATISTICS", "The study of collecting and analyzing data"),
    ("PROBABILITY", "A measure of how likely an event is"),
    ("HISTORY", "The study of past events"),
    ("CULTURE", "Shared customs, ideas, and practices"),
    ("LANGUAGE", "A system used for communication"),
    ("LIBRARY", "A place or collection where books can be borrowed"),
    ("COMPASS", "An instrument that shows direction"),
    ("OCEAN", "A very large body of salt water"),
    ("DESERT", "A dry region receiving very little rain"),
    ("MOUNTAIN", "A large natural elevation of Earth's surface"),
    ("VOLCANO", "An opening through which molten rock may escape"),
    ("RAINBOW", "A colored arc caused by light and water droplets"),
    ("CURIOSITY", "A strong desire to learn or know something"),
    ("CREATIVITY", "The ability to produce original ideas"),
    ("DISCOVERY", "Finding something previously unknown"),
    ("INNOVATION", "A new idea, method, or product"),
    ("PUZZLE", "A game or problem that tests ingenuity"),
    ("CROSSWORD", "A word puzzle with intersecting answers"),
    ("CLUE", "A hint that helps solve a puzzle"),
    ("DIAGONAL", "A line joining opposite corners"),
    ("HORIZONTAL", "Parallel to the horizon"),
    ("VERTICAL", "At right angles to the horizon"),
    ("PATTERN", "A repeated or recognizable arrangement"),
    ("KEYBOARD", "An input device with keys"),
    ("MONITOR", "A screen that displays computer output"),
    ("HEADPHONE", "A device worn over the ears for audio"),
    ("SOFTWARE", "Programs and other operating information"),
    ("HARDWARE", "The physical parts of a computer"),
    ("ROUTER", "A device that directs data between networks"),
    ("SATELLITE", "An object that orbits a planet"),
    ("ASTEROID", "A small rocky body orbiting the Sun"),
    ("COMET", "An icy object that can form a glowing tail"),
    ("MAGNET", "An object that produces a magnetic field"),
    ("FREQUENCY", "The number of cycles or events per unit of time"),
    ("AMPLITUDE", "The maximum displacement of a wave"),
    ("SPECTRUM", "A range of different wavelengths or values"),
    ("CHEMISTRY", "The study of matter and its transformations"),
    ("ELEMENT", "A substance made of one kind of atom"),
    ("REACTION", "A process in which substances change"),
    ("CRYSTAL", "A solid with an orderly repeating structure"),
    ("BIOLOGY", "The study of living organisms"),
    ("CELL", "The basic structural unit of life"),
    ("GENETICS", "The study of heredity"),
    ("EVOLUTION", "Change in inherited traits across generations"),
    ("BACTERIA", "Microscopic single-celled organisms"),
    ("CLIMATE", "Long-term patterns of weather"),
    ("WEATHER", "The condition of the atmosphere at a given time"),
    ("FOREST", "A large area covered mainly by trees"),
    ("PLANET", "A large body orbiting a star"),
    ("ASTRONOMY", "The scientific study of space"),
    ("ENGINE", "A machine that converts energy into motion"),
    ("DESIGN", "A plan or specification for making something"),
    ("BLUEPRINT", "A detailed technical plan"),
    ("PROTOTYPE", "An early model used to test an idea"),
    ("MACHINE", "A device that uses energy to perform work"),
    ("AUTOMATION", "Using technology to perform tasks with less human input"),
    ("ARTIFICIAL", "Made by people rather than occurring naturally"),
    ("INTELLIGENCE", "The ability to learn, understand, and solve problems"),
    ("VISION", "The ability to see or a future goal"),
    ("SPEAKER", "A device that converts electrical signals into sound"),
    ("CAMERA", "A device used to capture images"),
    ("DISPLAY", "A screen or visual presentation"),
    ("WIRELESS", "Communicating without physical cables"),
    ("PASSWORD", "A secret string used to verify access"),
    ("SECURITY", "Protection against danger or unauthorized access"),
    ("PRIVACY", "The ability to control access to personal information"),
    ("CLOUD", "Remote computing services delivered over a network"),
    ("SERVER", "A computer that provides services to other computers"),
    ("CLIENT", "A program or device that requests a service"),
    ("SOURCE", "The original code written by a programmer"),
    ("SYNTAX", "The rules that define valid program structure"),
    ("LOGIC", "Reasoning according to consistent rules"),
    ("COMPUTE", "To calculate or process information"),
    ("FORMULA", "A mathematical rule written using symbols"),
    ("GRAPH", "A visual representation of relationships or data"),
    ("ANGLE", "The space between two intersecting lines"),
    ("CIRCLE", "A shape whose points are equally distant from its center"),
    ("RADIUS", "A line from a circle's center to its edge"),
    ("DIAMETER", "A line across a circle through its center"),
    ("PERIMETER", "The distance around a two-dimensional shape"),
    ("AREA", "The amount of surface inside a boundary"),
    ("VOLUME", "The amount of three-dimensional space occupied"),
    ("RATIO", "A comparison of two quantities"),
    ("SOLUTION", "An answer to a problem"),
    ("CHALLENGE", "A task that tests someone's ability"),
    ("STRATEGY", "A plan designed to achieve a goal"),
    ("FOCUS", "The act of giving attention to one thing"),
    ("PROGRESS", "Movement toward a goal"),
    ("PERSISTENCE", "Continuing despite difficulty"),
    ("LEARNING", "The process of gaining knowledge or skill"),
    ("EXPERIMENT", "A test designed to investigate a question"),
    ("EVIDENCE", "Information that supports a conclusion"),
    ("HYPOTHESIS", "A testable proposed explanation"),
    ("ANALYSIS", "Detailed examination of information"),
    ("RESEARCH", "Systematic investigation to discover facts"),
    ("QUESTION", "A sentence or request asking for information"),
    ("ANSWER", "A response to a question"),
    ("KNOWLEDGE", "Information and skills gained through learning"),
    ("IDEA", "A thought or suggestion"),
    ("PROJECT", "A planned piece of work"),
    ("COLLABORATE", "Work together toward a shared goal"),
    ("TEAMWORK", "Cooperative effort by a group"),
    ("COMMUNITY", "A group of people sharing a place or interest"),
    ("HORIZON", "The apparent line where Earth and sky meet"),
    ("COMPLETE", "Having all necessary parts"),
    ("ACCURACY", "The degree of closeness to the correct value"),
    ("PRECISION", "The consistency of repeated measurements"),
    ("CONNECTION", "A relationship or link between things"),
    ("CROSSING", "A place where two paths meet"),
    ("INTERSECT", "To meet or cross at a point"),
]

@dataclass
class Entry:
    word: str
    clue: str
    row: int
    col: int
    direction: str
    number: int = 0
    revealed: bool = False

    def cells(self):
        dr, dc = (0, 1) if self.direction == "Across" else (1, 0)
        return [(self.row + dr * i, self.col + dc * i) for i in range(self.length)]

    @property
    def length(self):
        return len(self.word)


class CrosswordBuilder:
    def __init__(self, size=SIZE, seed=None):
        self.size = size
        self.rng = random.Random(seed)
        self.grid = [["" for _ in range(size)] for _ in range(size)]
        self.entries = []

    def add_word(self, word, clue):
        for score, row, col, direction in self.candidates(word):
            if self.placement_score(word, row, col, direction) is None:
                continue
            dr, dc = (0, 1) if direction == "Across" else (1, 0)
            for i, letter in enumerate(word):
                self.grid[row + dr * i][col + dc * i] = letter
            self.entries.append(Entry(word, clue, row, col, direction))
            return True
        return False

    def build(self):
        pool = [(w, clue) for w, clue in WORDS if 3 <= len(w) <= self.size]
        self.rng.shuffle(pool)
        pool.sort(key=lambda item: len(item[0]), reverse=True)
        for word, clue in pool:
            self.add_word(word, clue)
        self.number_entries()
        return self.grid, self.entries

    def candidates(self, word):
        options = []
        if not self.entries:
            row = self.size // 2
            col = (self.size - len(word)) // 2
            return [(0, row, col, "Across")]
        for r in range(self.size):
            for c in range(self.size):
                existing = self.grid[r][c]
                if not existing:
                    continue
                for i, letter in enumerate(word):
                    if letter != existing:
                        continue
                    for direction in ("Across", "Down"):
                        dr, dc = (0, 1) if direction == "Across" else (1, 0)
                        start_r, start_c = r - dr * i, c - dc * i
                        score = self.placement_score(word, start_r, start_c, direction)
                        if score is not None:
                            options.append((score, start_r, start_c, direction))
        options.sort(key=lambda item: (item[0], self.rng.random()), reverse=True)
        return options[:120]

    def inside(self, r, c):
        return 0 <= r < self.size and 0 <= c < self.size

    def number_entries(self):
        starts = {}
        for entry in self.entries:
            starts.setdefault((entry.row, entry.col), []).append(entry)
        number = 1
        for pos in sorted(starts):
            for entry in starts[pos]:
                entry.number = number
            number += 1
        self.entries.sort(key=lambda e: (e.number, e.direction != "Across"))

    def placement_score(self, word, row, col, direction):
        dr, dc = (0, 1) if direction == "Across" else (1, 0)
        end_r = row + dr * (len(word) - 1)
        end_c = col + dc * (len(word) - 1)
        if not self.inside(row, col) or not self.inside(end_r, end_c):
            return None
        before = (row - dr, col - dc)
        after = (end_r + dr, end_c + dc)
        if self.inside(*before) and self.grid[before[0]][before[1]]:
            return None
        if self.inside(*after) and self.grid[after[0]][after[1]]:
            return None
        overlaps = 0
        for i, letter in enumerate(word):
            r, c = row + dr * i, col + dc * i
            current = self.grid[r][c]
            if current and current != letter:
                return None
            if current == letter:
                overlaps += 1
            else:
                if direction == "Across":
                    neighbors = [(r - 1, c), (r + 1, c)]
                else:
                    neighbors = [(r, c - 1), (r, c + 1)]
                for nr, nc in neighbors:
                    if self.inside(nr, nc) and self.grid[nr][nc]:
                        return None
        if self.entries and overlaps == 0:
            return None
        if overlaps == len(word):
            return None
        return overlaps


class CrosswordGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Crossword Forge")
        self.root.geometry("1220x850")
        self.root.minsize(980, 700)
        self.root.configure(bg="#101827")
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TButton", font=("Segoe UI", 10), padding=7)
        self.style.configure("TCombobox", fieldbackground="#1d2a3d", background="#1d2a3d")
        self.entries = []
        self.grid = []
        self.solution = []
        self.user_grid = []
        self.selected = None
        self.active_direction = "Across"
        self.cell_widgets = {}
        self.cell_numbers = {}
        self.completed = set()
        self.errors = 0
        self.hints_used = 0
        self.seconds = 0
        self.running = True
        self.paused = False
        self.puzzle_seed = random.randrange(1, 10**9)
        self.make_layout()
        self.new_game()
        self.tick()
        self.root.bind("<Key>", self.on_key)
        self.root.bind("<Left>", lambda e: self.move(-1, 0))
        self.root.bind("<Right>", lambda e: self.move(1, 0))
        self.root.bind("<Up>", lambda e: self.move(0, -1))
        self.root.bind("<Down>", lambda e: self.move(0, 1))
        self.root.bind("<Tab>", self.switch_direction)
        self.root.bind("<space>", self.switch_direction)
        self.root.bind("<BackSpace>", self.backspace)
        self.root.bind("<Delete>", self.clear_cell)
        self.root.bind("<Control-s>", lambda e: self.save_game())
        self.root.bind("<Control-n>", lambda e: self.new_game())

    def advance_cell(self):
        cells = self.selected.cells()
        r, c = getattr(self, "current_cell", cells[0])
        try:
            index = cells.index((r, c))
        except ValueError:
            index = 0
        if index < len(cells) - 1:
            self.current_cell = cells[index + 1]
        self.update_active_clue()

    def backspace(self, event=None):
        if not self.selected:
            return "break"
        r, c = getattr(self, "current_cell", (self.selected.row, self.selected.col))
        if self.user_grid[r][c]:
            self.user_grid[r][c] = ""
        else:
            cells = self.selected.cells()
            idx = cells.index((r, c))
            if idx > 0:
                r, c = cells[idx - 1]
                self.current_cell = (r, c)
                self.user_grid[r][c] = ""
        self.draw_board()
        return "break"

    def check_completion(self):
        for entry in self.entries:
            if all(self.user_grid[r][c] == entry.word[i] for i, (r, c) in enumerate(entry.cells())):
                self.completed.add((entry.number, entry.direction))
        self.update_progress()
        if len(self.completed) == len(self.entries):
            self.status.config(text="COMPLETED")
            messagebox.showinfo("Puzzle complete", f"Excellent work!\nTime: {self.format_time(self.seconds)}\nHints used: {self.hints_used}")

    def check_word(self):
        if not self.selected:
            return
        wrong = []
        for i, (r, c) in enumerate(self.selected.cells()):
            if self.user_grid[r][c] and self.user_grid[r][c] != self.selected.word[i]:
                wrong.append((r, c))
        if wrong:
            self.errors += len(wrong)
            messagebox.showinfo("Check word", f"{len(wrong)} incorrect letter(s) in this entry.")
        else:
            messagebox.showinfo("Check word", "No incorrect letters so far.")

    def clear_cell(self, event=None):
        if self.selected:
            r, c = getattr(self, "current_cell", (self.selected.row, self.selected.col))
            self.user_grid[r][c] = ""
            self.draw_board()
        return "break"

    def click_board(self, event):
        if self.paused or not hasattr(self, "origin"):
            return
        ox, oy = self.origin
        c = int((event.x - ox) / self.cell_size)
        r = int((event.y - oy) / self.cell_size)
        if not (0 <= r < SIZE and 0 <= c < SIZE) or not self.solution[r][c]:
            return
        candidates = [e for e in self.entries if (r, c) in e.cells()]
        preferred = [e for e in candidates if e.direction == self.active_direction]
        if not preferred and candidates:
            self.active_direction = candidates[0].direction
        elif len(candidates) > 1 and self.selected and (r, c) == (self.selected.row, self.selected.col):
            self.active_direction = "Down" if self.active_direction == "Across" else "Across"
        self.selected = next((e for e in candidates if e.direction == self.active_direction), candidates[0])
        self.select_cell(r, c)
        self.update_active_clue()
        self.draw_board()

    def current_entry(self):
        return self.selected

    def draw_board(self, event=None):
        if not hasattr(self, "canvas") or not self.grid:
            return
        self.canvas.delete("all")
        width = max(1, self.canvas.winfo_width())
        height = max(1, self.canvas.winfo_height())
        cell = min((width - 20) / SIZE, (height - 20) / SIZE)
        cell = max(12, cell)
        self.cell_size = cell
        board_w = cell * SIZE
        board_h = cell * SIZE
        ox = (width - board_w) / 2
        oy = (height - board_h) / 2
        self.origin = (ox, oy)
        number_map = {}
        for entry in self.entries:
            number_map[(entry.row, entry.col)] = entry.number
        self.cell_numbers = number_map
        for r in range(SIZE):
            for c in range(SIZE):
                x1, y1 = ox + c * cell, oy + r * cell
                x2, y2 = x1 + cell, y1 + cell
                letter = self.solution[r][c]
                if not letter:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="#0b1220", outline="#0b1220")
                    continue
                fill = "#f0f4f8"
                if self.selected and (r, c) in self.selected.cells():
                    fill = "#9bd8d0" if self.active_direction == "Across" else "#a9c5f5"
                if self.selected and (r, c) == (self.selected.row, self.selected.col):
                    fill = "#f7c66d"
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline="#b8c5d3", width=0.6)
                number = number_map.get((r, c))
                if number:
                    self.canvas.create_text(x1 + 3, y1 + 2, text=str(number), anchor="nw",
                                            fill="#3b4b5e", font=("Segoe UI", max(5, int(cell * .24))))
                value = self.user_grid[r][c]
                if value:
                    self.canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2 + 2, text=value,
                                            fill="#16243a", font=("Segoe UI", max(8, int(cell * .58)), "bold"))
                if self.paused:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="#101827", stipple="gray50", outline="")
        if self.paused:
            self.canvas.create_text(width / 2, height / 2, text="PAUSED", fill="#ffffff",
                                    font=("Segoe UI", 26, "bold"))

    def enter_letter(self, letter):
        if not self.selected:
            if self.entries:
                self.selected = self.entries[0]
                self.current_cell = (self.selected.row, self.selected.col)
            else:
                return
        r, c = getattr(self, "current_cell", (self.selected.row, self.selected.col))
        if not self.solution[r][c]:
            return
        self.user_grid[r][c] = letter
        self.advance_cell()
        self.check_completion()
        self.draw_board()

    def format_time(self, seconds):
        minutes, sec = divmod(seconds, 60)
        hours, minutes = divmod(minutes, 60)
        return f"{hours:02d}:{minutes:02d}:{sec:02d}" if hours else f"{minutes:02d}:{sec:02d}"

    def load_game(self):
        if not SAVE_FILE.exists():
            messagebox.showinfo("Load game", "No saved puzzle was found.")
            return
        try:
            data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
            builder = CrosswordBuilder(SIZE, data["seed"])
            self.solution, self.entries = builder.build()
            self.grid = self.solution
            self.user_grid = data["user_grid"]
            self.seconds = data.get("seconds", 0)
            self.hints_used = data.get("hints", 0)
            self.errors = data.get("errors", 0)
            index = data.get("selected")
            self.selected = self.entries[index] if index is not None and index < len(self.entries) else None
            self.current_cell = tuple(data.get("current_cell") or (0, 0))
            self.active_direction = data.get("direction", "Across")
            self.puzzle_seed = data["seed"]
            self.completed.clear()
            self.populate_clues()
            self.check_completion()
            self.draw_board()
            self.status.config(text="LOADED")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            messagebox.showerror("Load failed", f"Could not load the save file.\n{exc}")

    def make_button(self, parent, label, command):
        return tk.Button(parent, text=label, command=command, bg="#223650", fg="#e5edf7",
                         activebackground="#315174", activeforeground="#ffffff",
                         relief="flat", bd=0, cursor="hand2", font=("Segoe UI", 9, "bold"),
                         padx=12, pady=7)

    def make_clue_list(self, parent):
        frame = tk.Frame(parent, bg="#16243a")
        frame.pack(fill="both", expand=True)
        scroll = tk.Scrollbar(frame)
        scroll.pack(side="right", fill="y")
        listing = tk.Listbox(frame, bg="#16243a", fg="#cbd8e8", selectbackground="#315174",
                             selectforeground="#ffffff", relief="flat", bd=0,
                             font=("Segoe UI", 9), activestyle="none",
                             yscrollcommand=scroll.set, exportselection=False)
        listing.pack(side="left", fill="both", expand=True)
        scroll.config(command=listing.yview)
        listing.bind("<<ListboxSelect>>", lambda e, box=listing: self.select_from_list(box))
        return listing

    def make_layout(self):
        header = tk.Frame(self.root, bg="#101827")
        header.pack(fill="x", padx=22, pady=(16, 8))
        title = tk.Label(header, text="CROSSWORD FORGE", bg="#101827", fg="#f3f6fb",
                         font=("Segoe UI", 22, "bold"))
        title.pack(side="left")
        tk.Label(header, text="25 × 25  •  WORD PUZZLE", bg="#101827", fg="#7f91aa",
                 font=("Segoe UI", 10, "bold")).pack(side="left", padx=18, pady=9)
        self.status = tk.Label(header, text="READY", bg="#16243a", fg="#8ce3c2",
                               font=("Segoe UI", 9, "bold"), padx=12, pady=7)
        self.status.pack(side="right")
        toolbar = tk.Frame(self.root, bg="#101827")
        toolbar.pack(fill="x", padx=22, pady=8)
        self.make_button(toolbar, "New puzzle", self.new_game).pack(side="left", padx=(0, 7))
        self.make_button(toolbar, "Check word", self.check_word).pack(side="left", padx=7)
        self.make_button(toolbar, "Reveal letter", self.reveal_letter).pack(side="left", padx=7)
        self.make_button(toolbar, "Reveal word", self.reveal_word).pack(side="left", padx=7)
        self.make_button(toolbar, "Save", self.save_game).pack(side="left", padx=7)
        self.make_button(toolbar, "Load", self.load_game).pack(side="left", padx=7)
        self.make_button(toolbar, "Pause", self.toggle_pause).pack(side="left", padx=7)
        self.timer_label = tk.Label(toolbar, text="00:00", bg="#101827", fg="#c8d4e4",
                                    font=("Consolas", 13, "bold"))
        self.timer_label.pack(side="right", padx=10)
        self.progress_label = tk.Label(toolbar, text="0 / 0 solved", bg="#101827", fg="#8c9db4",
                                        font=("Segoe UI", 10))
        self.progress_label.pack(side="right", padx=14)
        body = tk.Frame(self.root, bg="#101827")
        body.pack(fill="both", expand=True, padx=22, pady=(8, 18))
        board_wrap = tk.Frame(body, bg="#17243a", padx=10, pady=10)
        board_wrap.pack(side="left", fill="both", expand=True)
        self.canvas = tk.Canvas(board_wrap, bg="#0b1220", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.draw_board)
        self.canvas.bind("<Button-1>", self.click_board)
        side = tk.Frame(body, bg="#101827", width=330)
        side.pack(side="right", fill="y", padx=(16, 0))
        side.pack_propagate(False)
        self.clue_title = tk.Label(side, text="PUZZLE CLUES", bg="#101827", fg="#f3f6fb",
                                    font=("Segoe UI", 14, "bold"), anchor="w")
        self.clue_title.pack(fill="x", pady=(0, 8))
        self.active_clue = tk.Label(side, text="Select a numbered cell to begin.",
                                    bg="#1b2a40", fg="#d9e6f5", justify="left",
                                    anchor="w", wraplength=300, padx=12, pady=12,
                                    font=("Segoe UI", 10))
        self.active_clue.pack(fill="x", pady=(0, 10))
        switch = tk.Frame(side, bg="#101827")
        switch.pack(fill="x", pady=(0, 10))
        self.make_button(switch, "Across", lambda: self.set_direction("Across")).pack(side="left", expand=True, fill="x", padx=(0, 4))
        self.make_button(switch, "Down", lambda: self.set_direction("Down")).pack(side="left", expand=True, fill="x", padx=(4, 0))
        self.clue_notebook = ttk.Notebook(side)
        self.clue_notebook.pack(fill="both", expand=True)
        self.across_frame = tk.Frame(self.clue_notebook, bg="#16243a")
        self.down_frame = tk.Frame(self.clue_notebook, bg="#16243a")
        self.clue_notebook.add(self.across_frame, text="Across")
        self.clue_notebook.add(self.down_frame, text="Down")
        self.across_list = self.make_clue_list(self.across_frame)
        self.down_list = self.make_clue_list(self.down_frame)
        footer = tk.Label(self.root, text="Type letters • Arrow keys move • Tab switches direction • Ctrl+S saves",
                          bg="#101827", fg="#62758e", font=("Segoe UI", 9))
        footer.pack(side="bottom", pady=(0, 10))

    def move(self, dc, dr):
        if not self.selected:
            return
        r, c = getattr(self, "current_cell", (self.selected.row, self.selected.col))
        nr, nc = r + dr, c + dc
        if 0 <= nr < SIZE and 0 <= nc < SIZE and self.solution[nr][nc]:
            self.current_cell = (nr, nc)
            candidates = [e for e in self.entries if (nr, nc) in e.cells() and e.direction == self.active_direction]
            if candidates:
                self.selected = candidates[0]
            self.update_active_clue()
            self.draw_board()

    def new_game(self):
        self.puzzle_seed = random.randrange(1, 10**9)
        builder = CrosswordBuilder(SIZE, self.puzzle_seed)
        self.solution, self.entries = builder.build()
        self.grid = self.solution
        self.user_grid = [["" for _ in range(SIZE)] for _ in range(SIZE)]
        self.selected = None
        self.active_direction = "Across"
        self.completed.clear()
        self.errors = 0
        self.hints_used = 0
        self.seconds = 0
        self.paused = False
        self.populate_clues()
        self.draw_board()
        self.update_progress()
        self.update_active_clue()
        self.status.config(text=f"{len(self.entries)} WORDS")
        if len(self.entries) < 12:
            messagebox.showwarning("Puzzle generation", "This puzzle has fewer entries than expected. Create another puzzle.")

    def on_key(self, event):
        if self.paused:
            return
        if event.keysym in ("Left", "Right", "Up", "Down", "Tab", "space", "BackSpace", "Delete",
                            "Shift_L", "Shift_R", "Control_L", "Control_R"):
            return
        if event.char and event.char.isalpha():
            self.enter_letter(event.char.upper())
        return "break"

    def populate_clues(self):
        self.across_list.delete(0, "end")
        self.down_list.delete(0, "end")
        self.across_entries = [e for e in self.entries if e.direction == "Across"]
        self.down_entries = [e for e in self.entries if e.direction == "Down"]
        for entry in self.across_entries:
            self.across_list.insert("end", f"{entry.number:02d}. {entry.clue}  ({entry.length})")
        for entry in self.down_entries:
            self.down_list.insert("end", f"{entry.number:02d}. {entry.clue}  ({entry.length})")

    def reveal_letter(self):
        if not self.selected:
            return
        r, c = getattr(self, "current_cell", (self.selected.row, self.selected.col))
        idx = self.selected.cells().index((r, c))
        self.user_grid[r][c] = self.selected.word[idx]
        self.hints_used += 1
        self.draw_board()
        self.check_completion()

    def reveal_word(self):
        if not self.selected:
            return
        for i, (r, c) in enumerate(self.selected.cells()):
            self.user_grid[r][c] = self.selected.word[i]
        self.hints_used += 1
        self.check_completion()
        self.draw_board()

    def run(self):
        self.root.mainloop()

    def save_game(self):
        data = {
            "seed": self.puzzle_seed,
            "user_grid": self.user_grid,
            "seconds": self.seconds,
            "hints": self.hints_used,
            "errors": self.errors,
            "selected": self.entries.index(self.selected) if self.selected in self.entries else None,
            "current_cell": getattr(self, "current_cell", None),
            "direction": self.active_direction,
        }
        try:
            SAVE_FILE.write_text(json.dumps(data), encoding="utf-8")
            self.status.config(text="SAVED")
        except OSError as exc:
            messagebox.showerror("Save failed", str(exc))

    def select_cell(self, row, col):
        if self.selected and (row, col) in self.selected.cells():
            self.current_cell = (row, col)
        else:
            self.current_cell = (row, col)
        self.update_active_clue()

    def select_from_list(self, listing):
        selection = listing.curselection()
        if not selection:
            return
        entries = self.across_entries if listing is self.across_list else self.down_entries
        entry = entries[selection[0]]
        self.selected = entry
        self.active_direction = entry.direction
        self.current_cell = (entry.row, entry.col)
        for r, c in entry.cells():
            if not self.user_grid[r][c]:
                self.current_cell = (r, c)
                break
        self.update_active_clue()
        self.draw_board()

    def set_direction(self, direction):
        self.active_direction = direction
        if self.selected:
            r, c = getattr(self, "current_cell", (self.selected.row, self.selected.col))
            candidates = [e for e in self.entries if e.direction == direction and (r, c) in e.cells()]
            if candidates:
                self.selected = candidates[0]
            self.update_active_clue()
            self.draw_board()

    def switch_direction(self, event=None):
        self.set_direction("Down" if self.active_direction == "Across" else "Across")
        return "break"

    def tick(self):
        if not self.paused:
            self.seconds += 1
            self.timer_label.config(text=self.format_time(self.seconds))
        self.root.after(1000, self.tick)

    def toggle_pause(self):
        self.paused = not self.paused
        self.draw_board()
        self.status.config(text="PAUSED" if self.paused else "IN PROGRESS")

    def update_active_clue(self):
        entry = self.current_entry()
        if not entry:
            return
        self.active_clue.config(text=f"{entry.number}. {entry.direction.upper()}  •  {entry.length} letters\n\n{entry.clue}")
        self.clue_notebook.select(self.across_frame if entry.direction == "Across" else self.down_frame)
        listing = self.across_list if entry.direction == "Across" else self.down_list
        entries = self.across_entries if entry.direction == "Across" else self.down_entries
        try:
            index = entries.index(entry)
            listing.selection_clear(0, "end")
            listing.selection_set(index)
            listing.see(index)
        except ValueError:
            pass

    def update_progress(self):
        self.progress_label.config(text=f"{len(self.completed)} / {len(self.entries)} solved")


def main():
    root = tk.Tk()
    CrosswordGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
