# PYTHON UTILITY SUITE V4.7
# A PROGRAM BY KETANK
# SPECIAL THANKS TO MANISH SIR FOR GIVING ME THIS OPPORTUNITY TO WORK ON THIS PROJECT
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog
import math
import json
from typing import Dict, List, Tuple, Callable, Optional
from datetime import datetime

# =============================
# CONFIGURATION & CONSTANTS
# =============================
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class Config:
    """Application configuration constants"""
    WINDOW_WIDTH = 850
    WINDOW_HEIGHT = 720
    MIN_WIDTH = 720
    MIN_HEIGHT = 580
    
    # Colors
    BG_PRIMARY = "#F6F8FB"
    BG_SECONDARY = "#FFFFFF"
    BORDER_DEFAULT = "#EEF2F7"
    BORDER_HOVER = "#E6EEF9"
    TEXT_PRIMARY = "#111827"
    TEXT_SECONDARY = "#6B7280"
    ACCENT_PRIMARY = "#0B5ED7"
    ACCENT_HOVER = "#0A58CA"
    ERROR_COLOR = "#FF6B6B"
    SUCCESS_COLOR = "#10B981"
    
    # Fonts
    FONT_TITLE = ("Segoe UI", 20, "bold")
    FONT_SUBTITLE = ("Segoe UI", 12)
    FONT_HEADER = ("Segoe UI", 18, "bold")
    FONT_BODY = ("Segoe UI", 13)
    FONT_BODY_BOLD = ("Segoe UI", 13, "bold")
    FONT_RESULT = ("Segoe UI", 17)
    FONT_MONO = ("Consolas", 17)
    FONT_SMALL = ("Segoe UI", 10)
    
    # Animation timings (ms)
    ANIM_PRESS_DURATION = 140
    ANIM_HOVER_DURATION = 200

# =============================
# UTILITY FUNCTIONS
# =============================
def center_window(root: ctk.CTk, w: int = None, h: int = None) -> None:
    """Center window on screen"""
    w = w or Config.WINDOW_WIDTH
    h = h or Config.WINDOW_HEIGHT
    ws = root.winfo_screenwidth()
    hs = root.winfo_screenheight()
    x = (ws // 2) - (w // 2)
    y = (hs // 2) - (h // 2)
    root.geometry(f"{w}x{h}+{x}+{y}")

def show_error(msg: str, title: str = "Error") -> None:
    """Display error dialog"""
    messagebox.showerror(title, msg)

def show_info(msg: str, title: str = "Information") -> None:
    """Display info dialog"""
    messagebox.showinfo(title, msg)

def validate_number(value: str, allow_negative: bool = True) -> Tuple[bool, Optional[float]]:
    """
    Validate if string is a valid number
    Returns: (is_valid, parsed_value)
    """
    try:
        num = float(value.strip())
        if not allow_negative and num < 0:
            return False, None
        return True, num
    except (ValueError, AttributeError):
        return False, None

def validate_integer(value: str, allow_negative: bool = True) -> Tuple[bool, Optional[int]]:
    """
    Validate if string is a valid integer
    Returns: (is_valid, parsed_value)
    """
    try:
        num = int(value.strip())
        if not allow_negative and num < 0:
            return False, None
        return True, num
    except (ValueError, AttributeError):
        return False, None

# =============================
# MAIN APPLICATION CLASS
# =============================
class UtilitySuiteCTK:
    """Main application class for Python Utility Suite"""
    
    def __init__(self, root: ctk.CTk):
        self.root = root
        self._setup_window()
        self._setup_ui()
        self._bind_global_shortcuts()
        
        # Navigation history for better back button functionality
        self.navigation_history: List[Callable] = []
        
        # Show main menu
        self.show_main_menu()
    
    def _setup_window(self) -> None:
        """Configure main window properties"""
        self.root.title("Python Utility Suite — by KetanK")
        center_window(self.root)
        self.root.minsize(Config.MIN_WIDTH, Config.MIN_HEIGHT)
        
        # Grid configuration
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
    
    def _setup_ui(self) -> None:
        """Setup main UI container"""
        self.container = ctk.CTkFrame(
            self.root,
            corner_radius=12,
            fg_color=Config.BG_PRIMARY
        )
        self.container.grid(sticky="nsew", padx=14, pady=12)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.current_screen = None
    
    def _bind_global_shortcuts(self) -> None:
        """Bind global keyboard shortcuts"""
        self.root.bind("<Escape>", lambda e: self._handle_escape())
    
    def _handle_escape(self) -> None:
        """Handle Escape key press - go back or show confirmation"""
        if self.navigation_history:
            self.go_back()
        else:
            if messagebox.askyesno("Exit", "Do you want to exit the application?"):
                self.root.quit()
    
    # =============================
    # NAVIGATION METHODS
    # =============================
    def quick_transition(self, builder: Callable, add_to_history: bool = True) -> None:
        """
        Perform immediate screen transition
        
        Args:
            builder: Function that builds the new screen
            add_to_history: Whether to add current screen to navigation history
        """
        if self.current_screen and add_to_history:
            # Store current builder in history before transitioning
            pass
        
        # Destroy current screen
        if self.current_screen:
            try:
                self.current_screen.destroy()
            except Exception:
                pass
            self.current_screen = None
        
        # Build new screen
        try:
            builder()
        except Exception as e:
            show_error(f"Navigation error: {str(e)}")
            # Fallback to main menu
            self.show_main_menu()
    
    def go_back(self) -> None:
        """Navigate back to previous screen"""
        if self.navigation_history:
            previous = self.navigation_history.pop()
            self.quick_transition(previous, add_to_history=False)
        else:
            self.show_main_menu()
    
    # =============================
    # UI HELPER METHODS
    # =============================
    def _create_card(self, parent: ctk.CTkFrame, text: str, icon: str, 
                     command: Callable, btn_text: str = "Open") -> ctk.CTkFrame:
        """Create a menu card with hover effects"""
        card = ctk.CTkFrame(
            parent,
            corner_radius=10,
            fg_color=Config.BG_SECONDARY,
            border_width=1,
            border_color=Config.BORDER_DEFAULT
        )
        card.grid_columnconfigure(1, weight=1)
        
        # Icon
        icon_label = ctk.CTkLabel(
            card,
            text=icon,
            font=ctk.CTkFont(size=20)
        )
        icon_label._base_size = 20
        icon_label.grid(row=0, column=0, padx=(12, 8), pady=12)
        
        # Label
        label = ctk.CTkLabel(
            card,
            text=text,
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        )
        label.grid(row=0, column=1, sticky="w", pady=12)
        
        # Action button
        btn = ctk.CTkButton(
            card,
            text=btn_text,
            width=100,
            command=lambda: self._on_card_click(command)
        )
        btn.grid(row=0, column=2, padx=12, pady=10)
        
        # Bind hover effects
        self._bind_card_hover(card, icon_label)
        
        return card
    
    def _bind_card_hover(self, card: ctk.CTkFrame, icon_label: ctk.CTkLabel) -> None:
        """Bind hover effects to card and its children"""
        widgets = [card] + list(card.winfo_children())
        
        for widget in widgets:
            widget.bind("<Enter>", lambda e, c=card, i=icon_label: self._card_hover_enter(c, i))
            widget.bind("<Leave>", lambda e, c=card, i=icon_label: self._card_hover_leave(c, i))
    
    def _card_hover_enter(self, card: ctk.CTkFrame, icon_label: ctk.CTkLabel) -> None:
        """Handle card hover enter"""
        try:
            card.configure(
                border_color=Config.BORDER_HOVER,
                fg_color=Config.BG_SECONDARY,
                border_width=2
            )
            if icon_label:
                size = getattr(icon_label, "_base_size", 20)
                new_size = min(size + 4, 28)
                icon_label.configure(font=ctk.CTkFont(size=new_size))
        except Exception:
            pass
    
    def _card_hover_leave(self, card: ctk.CTkFrame, icon_label: ctk.CTkLabel) -> None:
        """Handle card hover leave"""
        try:
            card.configure(
                border_color=Config.BORDER_DEFAULT,
                fg_color=Config.BG_SECONDARY,
                border_width=1
            )
            if icon_label:
                size = getattr(icon_label, "_base_size", 20)
                icon_label.configure(font=ctk.CTkFont(size=size))
        except Exception:
            pass
    
    def _on_card_click(self, command: Callable) -> None:
        """Handle card button click"""
        self.quick_transition(command)
    
    def _create_placeholder(self, entry: ctk.CTkEntry, placeholder: str) -> None:
        """Add placeholder behavior to entry widget (kept but do not show by default)"""
        # store placeholder metadata but do NOT insert text — keep fields empty by default
        entry._placeholder = placeholder
        entry._has_placeholder = False
        # keep lightweight handlers in case behavior is later desired, but do not populate the field
        def on_focus_in(e):
            if getattr(entry, "_has_placeholder", False):
                entry.delete(0, "end")
                entry.configure(text_color=Config.TEXT_PRIMARY)
                entry._has_placeholder = False

        def on_focus_out(e):
            # do NOT auto-insert placeholder on focus out — leave field empty
            if getattr(entry, "_has_placeholder", False) and not entry.get().strip():
                entry.delete(0, "end")
                entry._has_placeholder = False

        entry.configure(text_color=Config.TEXT_PRIMARY)
        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)
    
    def _get_entry_value(self, entry: ctk.CTkEntry) -> str:
        """Get entry value, handling placeholder state"""
        if getattr(entry, "_has_placeholder", False):
            return ""
        return entry.get()
    
    # =============================
    # RESULT TEXT WIDGET HELPERS
    # =============================
    def _setup_result_text(self, text_widget: tk.Text) -> None:
        """Configure result text widget with styling"""
        try:
            text_widget.configure(
                font=Config.FONT_RESULT,
                bg=Config.BG_SECONDARY,
                fg=Config.TEXT_PRIMARY,
                relief="flat",
                bd=0,
                padx=12,
                pady=10,
                wrap="word"
            )
            
            # Configure tags for formatted output
            text_widget.tag_configure(
                "label",
                foreground="#374151",
                font=ctk.CTkFont(size=17, weight="bold")
            )
            text_widget.tag_configure(
                "value",
                foreground=Config.ACCENT_PRIMARY,
                font=Config.FONT_RESULT
            )
            text_widget.tag_configure(
                "mono",
                foreground="#0F172A",
                font=Config.FONT_MONO
            )
            text_widget.tag_configure(
                "header",
                foreground=Config.TEXT_PRIMARY,
                font=ctk.CTkFont(size=18, weight="bold"),
                underline=1
            )
            text_widget.tag_configure(
                "error",
                foreground=Config.ERROR_COLOR,
                font=Config.FONT_RESULT
            )
            text_widget.tag_configure(
                "success",
                foreground=Config.SUCCESS_COLOR,
                font=ctk.CTkFont(size=17, weight="bold")
            )
        except Exception:
            pass
    
    def _format_result(self, text_widget: tk.Text) -> None:
        """Apply formatting to result text"""
        try:
            content = text_widget.get("1.0", "end").rstrip()
            if not content:
                return
            
            text_widget.delete("1.0", "end")
            lines = content.splitlines()
            
            for i, line in enumerate(lines):
                line_stripped = line.strip()
                
                # Header (all caps, short line)
                if line_stripped.isupper() and len(line_stripped) < 40:
                    text_widget.insert("end", line_stripped + "\n", ("header",))
                    continue
                
                # Label: Value pairs
                if ":" in line:
                    parts = line.split(":", 1)
                    label, value = parts[0], parts[1]
                    text_widget.insert("end", label + ": ", ("label",))
                    
                    value_stripped = value.strip()
                    # Format lists/dicts prettily
                    if value_stripped.startswith(("[", "{", "(")):
                        try:
                            import ast
                            obj = ast.literal_eval(value_stripped)
                            pretty = json.dumps(obj, indent=2)
                            text_widget.insert("end", pretty, ("mono",))
                        except Exception:
                            text_widget.insert("end", value_stripped, ("value",))
                    else:
                        text_widget.insert("end", value_stripped, ("value",))
                    
                    if i < len(lines) - 1:
                        text_widget.insert("end", "\n")
                else:
                    # Plain text or lists
                    text_widget.insert("end", line)
                    if i < len(lines) - 1:
                        text_widget.insert("end", "\n")
        except Exception as e:
            # Restore original on error
            try:
                text_widget.delete("1.0", "end")
                text_widget.insert("1.0", content)
            except Exception:
                pass
    
    def _clear_result(self, text_widget: tk.Text) -> None:
        """Clear result text widget"""
        try:
            text_widget.delete("1.0", "end")
        except Exception:
            pass
    
    # =============================
    # SCREEN BUILDERS
    # =============================
    def show_main_menu(self) -> None:
        """Build and display main menu"""
        frame = ctk.CTkFrame(
            self.container,
            corner_radius=12,
            fg_color=Config.BG_PRIMARY
        )
        frame.grid(sticky="nsew", padx=12, pady=12)
        self.current_screen = frame
        frame.grid_columnconfigure(0, weight=1)
        
        # Header
        header = ctk.CTkFrame(frame, corner_radius=8, fg_color=Config.BG_SECONDARY)
        header.grid(row=0, column=0, sticky="ew", padx=6, pady=(10, 8))
        header.grid_columnconfigure(0, weight=1)
        
        title = ctk.CTkLabel(
            header,
            text="Python Utility Suite",
            font=Config.FONT_TITLE,
            anchor="w"
        )
        title.grid(row=0, column=0, sticky="w", padx=14, pady=(12, 2))
        
        subtitle = ctk.CTkLabel(
            header,
            text="A comprehensive collection of Python utilities with modern design",
            font=Config.FONT_SUBTITLE,
            text_color=Config.TEXT_SECONDARY,
            anchor="w"
        )
        subtitle.grid(row=1, column=0, sticky="w", padx=14, pady=(0, 12))
        
        # Menu container
        menu_frame = ctk.CTkScrollableFrame(
            frame,
            corner_radius=10,
            fg_color=Config.BG_SECONDARY
        )
        menu_frame.grid(row=1, column=0, sticky="nsew", padx=6, pady=(4, 10))
        menu_frame.grid_columnconfigure(0, weight=1)
        
        # Menu categories
        categories = [
            ("Basic Programs", lambda: self._show_basic_programs_menu(), "🧰"),
            ("Conditional Programs", lambda: self._show_conditional_programs_menu(), "🔎"),
            ("Looping Programs", lambda: self._show_looping_programs_menu(), "🔁"),
            ("List Programs", lambda: self._show_list_programs_menu(), "📋"),
        ]
        
        for i, (label, command, icon) in enumerate(categories):
            card = self._create_card(menu_frame, label, icon, command)
            card.grid(row=i, column=0, sticky="ew", padx=12, pady=(10 if i == 0 else 6, 0))
        
        # Exit card
        exit_card = ctk.CTkFrame(
            menu_frame,
            corner_radius=10,
            fg_color=Config.BG_SECONDARY,
            border_width=1,
            border_color=Config.BORDER_DEFAULT
        )
        exit_card.grid(row=len(categories), column=0, sticky="ew", padx=12, pady=12)
        
        ctk.CTkLabel(
            exit_card,
            text="❌  Exit Application",
            font=Config.FONT_BODY
        ).grid(row=0, column=0, sticky="w", padx=12, pady=12)
        
        ctk.CTkButton(
            exit_card,
            text="Quit",
            width=100,
            fg_color=Config.ERROR_COLOR,
            hover_color="#FF5252",
            command=self.root.quit
        ).grid(row=0, column=1, padx=12, pady=8)
        
        # Footer
        footer = ctk.CTkLabel(
            frame,
            text="💡 Tip: Press Esc to exit • Enter to execute • Clear to remove results and inputs",
            text_color="#94A3B8",
            font=Config.FONT_BODY
        )
        footer.grid(row=2, column=0, pady=(8, 6))
        
        # Make frame expandable
        frame.grid_rowconfigure(1, weight=1)
    
    def _create_submenu(self, title: str, items: List[Tuple[str, Callable, str]]) -> None:
        """Create a submenu screen"""
        frame = ctk.CTkFrame(
            self.container,
            corner_radius=12,
            fg_color=Config.BG_PRIMARY
        )
        frame.grid(sticky="nsew", padx=12, pady=12)
        self.current_screen = frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(frame, corner_radius=8, fg_color=Config.BG_SECONDARY)
        header.grid(row=0, column=0, sticky="ew", padx=6, pady=(8, 8))
        
        ctk.CTkLabel(
            header,
            text=title,
            font=Config.FONT_HEADER
        ).grid(row=0, column=0, sticky="w", padx=12, pady=10)
        
        ctk.CTkLabel(
            header,
            text="Select an operation to continue",
            text_color=Config.TEXT_SECONDARY,
            font=Config.FONT_SUBTITLE
        ).grid(row=1, column=0, sticky="w", padx=12, pady=(0, 12))
        
        # Content
        content = ctk.CTkScrollableFrame(
            frame,
            corner_radius=10,
            fg_color=Config.BG_SECONDARY
        )
        content.grid(row=1, column=0, sticky="nsew", padx=6, pady=6)
        content.grid_columnconfigure(0, weight=1)
        
        for i, (label, command, icon) in enumerate(items):
            card = self._create_card(content, label, icon, command, btn_text="Run")
            card.grid(row=i, column=0, sticky="ew", padx=12, pady=(10 if i == 0 else 6, 0))
        
        # Back button
        back_frame = ctk.CTkFrame(frame, fg_color=Config.BG_PRIMARY)
        back_frame.grid(row=2, column=0, sticky="ew", pady=(8, 6))
        
        ctk.CTkButton(
            back_frame,
            text="◀ Back to Main Menu",
            width=150,
            command=lambda: self.quick_transition(self.show_main_menu)
        ).grid(row=0, column=0, padx=12, pady=4, sticky="w")
    
    def _create_input_screen(
        self,
        title: str,
        fields: List[str],
        compute_func: Callable,
        bigger: bool = False,
        validation_func: Optional[Callable] = None,
        back_to: Optional[Callable] = None
    ) -> None:
        """Create a generic input screen with result output"""
        frame = ctk.CTkFrame(
            self.container,
            corner_radius=12,
            fg_color=Config.BG_PRIMARY
        )
        frame.grid(sticky="nsew", padx=12, pady=12)
        self.current_screen = frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(frame, corner_radius=8, fg_color=Config.BG_SECONDARY)
        header.grid(row=0, column=0, sticky="ew", padx=6, pady=(8, 8))
        
        ctk.CTkLabel(
            header,
            text=title,
            font=Config.FONT_HEADER
        ).pack(anchor="w", padx=12, pady=10)
        
        # Content container
        content = ctk.CTkFrame(
            frame,
            corner_radius=10,
            fg_color=Config.BG_SECONDARY,
            border_color=Config.BORDER_DEFAULT,
            border_width=1
        )
        content.grid(row=1, column=0, sticky="nsew", padx=6, pady=6)
        content.grid_columnconfigure(0, weight=1)
        content.grid_rowconfigure(1, weight=1)
        
        # Input area
        input_area = ctk.CTkFrame(content, fg_color=Config.BG_SECONDARY)
        input_area.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 6))
        
        entries = {}
        for field in fields:
            lbl = ctk.CTkLabel(
                input_area,
                text=field,
                anchor="w",
                font=Config.FONT_BODY
            )
            lbl.pack(fill="x", pady=(8, 2))
            
            entry = ctk.CTkEntry(input_area, font=Config.FONT_BODY)
            entry.pack(fill="x", pady=(0, 6))
            self._create_placeholder(entry, field)
            entries[field] = entry
        
        # Result area
        result_area = ctk.CTkFrame(content, fg_color=Config.BG_SECONDARY)
        result_area.grid(row=1, column=0, sticky="nsew", padx=12, pady=(4, 10))
        result_area.grid_columnconfigure(0, weight=1)
        result_area.grid_rowconfigure(1, weight=1)
        
        # Toolbar
        toolbar = ctk.CTkFrame(result_area, fg_color=Config.BG_SECONDARY)
        toolbar.grid(row=0, column=0, sticky="ew", pady=(2, 6))
        toolbar.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(
            toolbar,
            text="📊 Result",
            anchor="w",
            font=Config.FONT_BODY_BOLD
        ).grid(row=0, column=0, sticky="w")
        
        # Result text widget
        result_text = tk.Text(
            result_area,
            height=(14 if bigger else 10),
            bd=0,
            relief="flat",
            wrap="word"
        )
        result_text.grid(row=1, column=0, sticky="nsew", pady=6)
        self._setup_result_text(result_text)
        
        # Toolbar buttons
        def _clear_all_inputs_and_results() -> None:
            # clear result area
            self._clear_result(result_text)
            # clear and restore placeholders for all entry fields in this screen
            for ent in entries.values():
                try:
                    # remove any text and leave the field empty (no placeholder)
                    ent.delete(0, "end")
                    ent.configure(text_color=Config.TEXT_PRIMARY)
                    ent._has_placeholder = False
                except Exception:
                    pass

        ctk.CTkButton(
            toolbar,
            text="🗑️ Clear",
            width=80,
            command=_clear_all_inputs_and_results
        ).grid(row=0, column=3, padx=(4, 6))
        
        # Bottom buttons
        button_frame = ctk.CTkFrame(frame, fg_color=Config.BG_PRIMARY)
        button_frame.grid(row=2, column=0, sticky="ew", pady=(6, 8))
        
        def execute():
            """Execute computation with validation"""
            try:
                # Validate if function provided
                if validation_func:
                    valid, msg = validation_func(entries)
                    if not valid:
                        show_error(msg)
                        return
                
                compute_func(entries, result_text)
                self._format_result(result_text)
            except Exception as e:
                show_error(f"Computation error: {str(e)}")
        
        ctk.CTkButton(
            button_frame,
            text="▶ Execute",
            width=120,
            command=execute
        ).grid(row=0, column=0, padx=12, sticky="w")
        
        # Back to Main Menu (always present)
        ctk.CTkButton(
            button_frame,
            text="◀ Back to main menu",
            width=100,
            command=lambda: self.quick_transition(self.show_main_menu)
        ).grid(row=0, column=1, padx=8, sticky="w")
        
        # Optional: Back to Submenu (if caller provided back_to)
        if back_to:
            ctk.CTkButton(
                button_frame,
                text="↩ Back to submenu",
                width=180,
                command=lambda: self.quick_transition(back_to)
            ).grid(row=0, column=2, padx=8, sticky="w")
        
        # Bind Enter key to all entries
        for entry in entries.values():
            entry.bind("<Return>", lambda e: execute())
        
        # Focus first entry
        if entries:
            first_entry = list(entries.values())[0]
            first_entry.focus_set()
    
    # =============================
    # SUBMENU BUILDERS
    # =============================
    def _show_basic_programs_menu(self) -> None:
        """Show Basic Programs submenu"""
        items = [
            ("      Swap Numbers", self._swap_numbers_screen, "🔀"),
            ("      Simple Interest Calculator", self._simple_interest_screen, "💰"),
            ("Discount Calculator", self._discount_calculator_screen, "🏷️"),
            ("Temperature Conversion", self._temp_conversion_screen, "🌡️"),
        ]
        self._create_submenu("Basic Programs", items)
    
    def _show_conditional_programs_menu(self) -> None:
        """Show Conditional Programs submenu"""
        items = [
            ("Odd/Even Recognizer", self._odd_even_screen, "🔢"),
            ("Find Biggest Number", self._find_biggest_screen, "📈"),
            ("Leap Year Checker", self._leap_year_screen, "📅"),
        ]
        self._create_submenu("Conditional Programs", items)
    
    def _show_looping_programs_menu(self) -> None:
        """Show Looping Programs submenu"""
        items = [
            ("Fibonacci Sequence", self._fibonacci_screen, "➿"),
            ("Armstrong Number Checker", self._armstrong_screen, "💠"),
            ("Prime Number Checker", self._prime_screen, "🔔"),
            ("Palindrome Checker", self._palindrome_screen, "🔁"),
            ("Perfect Number Checker", self._perfect_number_screen, "🔷"),
        ]
        self._create_submenu("Looping Programs", items)
    
    def _show_list_programs_menu(self) -> None:
        """Show List Programs submenu"""
        items = [
            ("Find Biggest Element", self._list_biggest_screen, "🏔️"),
            ("     Sum of All Elements", self._list_sum_screen, "➕"),
            ("      Factorial of Each Element", self._list_factorial_screen, "🔢"),
        ]
        self._create_submenu("List Programs", items)
    
    # =============================
    # BASIC PROGRAMS
    # =============================
    def _swap_numbers_screen(self) -> None:
        """Swap numbers utility"""
        frame = ctk.CTkFrame(self.container, corner_radius=12, fg_color=Config.BG_PRIMARY)
        frame.grid(sticky="nsew", padx=12, pady=12)
        self.current_screen = frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkFrame(frame, corner_radius=8, fg_color=Config.BG_SECONDARY)
        header.grid(row=0, column=0, sticky="ew", padx=6, pady=(8, 8))
        ctk.CTkLabel(header, text="🔀 Swap Numbers", font=Config.FONT_HEADER).pack(anchor="w", padx=12, pady=10)
        
        # Content
        content = ctk.CTkFrame(frame, fg_color=Config.BG_SECONDARY, corner_radius=10, border_width=1, border_color=Config.BORDER_DEFAULT)
        content.grid(row=1, column=0, sticky="nsew", padx=6, pady=6)
        content.grid_columnconfigure(0, weight=1)
        content.grid_rowconfigure(1, weight=1)
        
        # Inputs
        input_frame = ctk.CTkFrame(content, fg_color=Config.BG_SECONDARY)
        input_frame.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 6))
        
        entries = {}
        for field in ["First number (a)", "Second number (b)", "Third number (c) — optional"]:
            ctk.CTkLabel(input_frame, text=field, anchor="w").pack(fill="x", pady=(8, 2))
            entry = ctk.CTkEntry(input_frame)
            entry.pack(fill="x", pady=(0, 6))
            self._create_placeholder(entry, field)
            entries[field] = entry
        
        # Result area
        result_frame = ctk.CTkFrame(content, fg_color=Config.BG_SECONDARY)
        result_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=(4, 10))
        result_frame.grid_columnconfigure(0, weight=1)
        result_frame.grid_rowconfigure(1, weight=1)
        
        ctk.CTkLabel(result_frame, text="📊 Result", font=Config.FONT_BODY_BOLD).grid(row=0, column=0, sticky="w", pady=(2, 6))
        
        result_text = tk.Text(result_frame, height=8, bd=0, relief="flat", wrap="word")
        result_text.grid(row=1, column=0, sticky="nsew", pady=6)
        self._setup_result_text(result_text)
        
        # Execute function
        def swap():
            try:
                a_val = self._get_entry_value(entries["First number (a)"])
                b_val = self._get_entry_value(entries["Second number (b)"])
                c_val = self._get_entry_value(entries["Third number (c) — optional"])
                
                if not a_val or not b_val:
                    show_error("Please enter at least two numbers")
                    return
                
                valid_a, a = validate_number(a_val)
                valid_b, b = validate_number(b_val)
                
                if not valid_a or not valid_b:
                    show_error("Please enter valid numbers for a and b")
                    return
                
                result_text.delete("1.0", "end")
                
                if c_val:
                    valid_c, c = validate_number(c_val)
                    if not valid_c:
                        show_error("Please enter a valid number for c")
                        return
                    
                    result_text.insert("1.0", 
                        f"BEFORE SWAP\n"
                        f"a = {a}\n"
                        f"b = {b}\n"
                        f"c = {c}\n\n"
                        f"AFTER SWAP (a→b→c→a)\n"
                        f"a = {c}\n"
                        f"b = {a}\n"
                        f"c = {b}"
                    )
                else:
                    result_text.insert("1.0",
                        f"BEFORE SWAP\n"
                        f"a = {a}\n"
                        f"b = {b}\n\n"
                        f"AFTER SWAP\n"
                        f"a = {b}\n"
                        f"b = {a}"
                    )
                
                self._format_result(result_text)
            except Exception as e:
                show_error(f"Error: {str(e)}")
        
        # Buttons
        btn_frame = ctk.CTkFrame(frame, fg_color=Config.BG_PRIMARY)
        btn_frame.grid(row=2, column=0, sticky="ew", pady=(6, 8))
        
        ctk.CTkButton(btn_frame, text="🔄 Swap", width=120, command=swap).grid(row=0, column=0, padx=12, sticky="w")
        ctk.CTkButton(btn_frame, text="◀ Back", width=100, command=lambda: self.quick_transition(self._show_basic_programs_menu)).grid(row=0, column=1, padx=8, sticky="w")
        
        for entry in entries.values():
            entry.bind("<Return>", lambda e: swap())
    
    def _simple_interest_screen(self) -> None:
        """Simple interest calculator"""
        def compute(entries, text_widget):
            p_val = self._get_entry_value(entries["Principal Amount (₹)"])
            r_val = self._get_entry_value(entries["Annual Interest Rate (%)"])
            t_val = self._get_entry_value(entries["Time (years)"])
            
            valid_p, p = validate_number(p_val, allow_negative=False)
            valid_r, r = validate_number(r_val, allow_negative=False)
            valid_t, t = validate_number(t_val, allow_negative=False)
            
            if not all([valid_p, valid_r, valid_t]):
                raise ValueError("Please enter valid positive numbers")
            
            si = (p * r * t) / 100
            total = p + si
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Principal: ₹{p:,.2f}\n"
                f"Rate: {r}% per year\n"
                f"Time: {t} years\n\n"
                f"Simple Interest: ₹{si:,.2f}\n"
                f"Total Amount: ₹{total:,.2f}"
            )
        
        fields = ["Principal Amount (₹)", "Annual Interest Rate (%)", "Time (years)"]
        self._create_input_screen("💰 Simple Interest Calculator", fields, compute, back_to=self._show_basic_programs_menu)
    
    def _discount_calculator_screen(self) -> None:
        """Discount calculator"""
        def compute(entries, text_widget):
            price_val = self._get_entry_value(entries["Original Price (₹)"])
            discount_val = self._get_entry_value(entries["Discount Percentage (%)"])
            
            valid_price, price = validate_number(price_val, allow_negative=False)
            valid_discount, discount = validate_number(discount_val, allow_negative=False)
            
            if not all([valid_price, valid_discount]):
                raise ValueError("Please enter valid positive numbers")
            
            if not 0 <= discount <= 100:
                raise ValueError("Discount must be between 0 and 100")
            
            discount_amount = price * (discount / 100)
            final_price = price - discount_amount
            savings_percent = discount
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Original Price: ₹{price:,.2f}\n"
                f"Discount: {discount}%\n\n"
                f"You Save: ₹{discount_amount:,.2f}\n"
                f"Final Price: ₹{final_price:,.2f}\n"
                f"Savings: {savings_percent:.1f}%"
            )
        
        fields = ["Original Price (₹)", "Discount Percentage (%)"]
        self._create_input_screen("🏷️ Discount Calculator", fields, compute, back_to=self._show_basic_programs_menu)
    
    def _temp_conversion_screen(self) -> None:
        """Temperature conversion"""
        def compute(entries, text_widget):
            temp_val = self._get_entry_value(entries["Temperature"])
            valid, temp = validate_number(temp_val)
            
            if not valid:
                raise ValueError("Please enter a valid number")
            
            # Ask for direction
            choice = messagebox.askquestion(
                "Conversion Direction",
                "Convert Celsius → Fahrenheit?\n\nYes: C→F\nNo: F→C"
            )
            
            text_widget.delete("1.0", "end")
            
            if choice == "yes":
                result = (temp * 9/5) + 32
                text_widget.insert("1.0",
                    f"Input: {temp}°C\n\n"
                    f"Result: {result:.2f}°F\n\n"
                    f"Formula: °F = (°C × 9/5) + 32"
                )
            else:
                result = (temp - 32) * 5/9
                text_widget.insert("1.0",
                    f"Input: {temp}°F\n\n"
                    f"Result: {result:.2f}°C\n\n"
                    f"Formula: °C = (°F - 32) × 5/9"
                )
        
        fields = ["Temperature"]
        self._create_input_screen("🌡️ Temperature Conversion", fields, compute, back_to=self._show_basic_programs_menu)
    
    # =============================
    # CONDITIONAL PROGRAMS
    # =============================
    def _odd_even_screen(self) -> None:
        """Odd/Even checker"""
        def compute(entries, text_widget):
            num_val = self._get_entry_value(entries["Enter a whole number"])
            valid, num = validate_integer(num_val)
            
            if not valid:
                raise ValueError("Please enter a valid integer")
            
            is_even = num % 2 == 0
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Number: {num}\n\n"
                f"Result: {'EVEN ✓' if is_even else 'ODD ✓'}\n\n"
                f"Explanation: {num} ÷ 2 = {num // 2} remainder {num % 2}"
            )
        
        fields = ["Enter a whole number"]
        self._create_input_screen("🔢 Odd/Even Recognizer", fields, compute, back_to=self._show_conditional_programs_menu)
    
    def _find_biggest_screen(self) -> None:
        """Find biggest number"""
        def compute(entries, text_widget):
            nums_val = self._get_entry_value(entries["Enter numbers (space-separated)"])
            
            try:
                nums = [float(x.strip()) for x in nums_val.split() if x.strip()]
            except ValueError:
                raise ValueError("Please enter valid numbers separated by spaces")
            
            if not nums:
                raise ValueError("Please enter at least one number")
            
            biggest = max(nums)
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Numbers: {nums}\n\n"
                f"Count: {len(nums)}\n"
                f"Biggest: {biggest}\n"
                f"Smallest: {min(nums)}\n"
                f"Average: {sum(nums)/len(nums):.2f}"
            )
        
        fields = ["Enter numbers (space-separated)"]
        self._create_input_screen("📈 Find Biggest Number", fields, compute, back_to=self._show_conditional_programs_menu)
    
    def _leap_year_screen(self) -> None:
        """Leap year checker"""
        def compute(entries, text_widget):
            year_val = self._get_entry_value(entries["Enter a year"])
            valid, year = validate_integer(year_val)
            
            if not valid or year < 1:
                raise ValueError("Please enter a valid year (positive integer)")
            
            is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Year: {year}\n\n"
                f"Result: {'LEAP YEAR ✓' if is_leap else 'NOT a leap year ✗'}\n\n"
            )
        fields = ["Enter a year"]
        self._create_input_screen("📅 Leap Year Checker", fields, compute, back_to=self._show_conditional_programs_menu)
    
    # =============================
    # LOOPING PROGRAMS
    # =============================
    def _fibonacci_screen(self) -> None:
        """Fibonacci sequence generator"""
        def compute(entries, text_widget):
            n_val = self._get_entry_value(entries["How many numbers?"])
            valid, n = validate_integer(n_val, allow_negative=False)
            
            if not valid or n < 1:
                raise ValueError("Please enter a positive integer")
            
            if n > 1000:
                raise ValueError("Please enter a number ≤ 1000")
            
            a, b = 0, 1
            sequence = []
            for _ in range(n):
                sequence.append(a)
                a, b = b, a + b
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"First {n} Fibonacci numbers:\n\n"
                f"{sequence}\n\n"
                f"Last number: {sequence[-1]:,}"
            )
        
        fields = ["How many numbers?"]
        self._create_input_screen("➿ Fibonacci Sequence", fields, compute, bigger=True, back_to=self._show_looping_programs_menu)
    
    def _armstrong_screen(self) -> None:
        """Armstrong number checker"""
        def compute(entries, text_widget):
            num_val = self._get_entry_value(entries["Enter a number"])
            valid, num = validate_integer(num_val, allow_negative=False)
            
            if not valid:
                raise ValueError("Please enter a valid non-negative integer")
            
            digits = str(num)
            n = len(digits)
            sum_powers = sum(int(d) ** n for d in digits)
            is_armstrong = (num == sum_powers)
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Number: {num}\n"
                f"Digits: {n}\n\n"
                f"Calculation: {' + '.join(f'{d}^{n}' for d in digits)}\n"
                f"Sum: {sum_powers}\n\n"
                f"Result: {'ARMSTRONG NUMBER ✓' if is_armstrong else 'NOT an Armstrong number ✗'}\n\n"
                f"Examples: 153, 370, 371, 407, 1634"
            )
        
        fields = ["Enter a number"]
        self._create_input_screen("💠 Armstrong Number Checker", fields, compute, back_to=self._show_looping_programs_menu)
    
    def _prime_screen(self) -> None:
        """Prime number checker"""
        def compute(entries, text_widget):
            num_val = self._get_entry_value(entries["Enter a number"])
            valid, num = validate_integer(num_val)
            
            if not valid:
                raise ValueError("Please enter a valid integer")
            
            if num < 2:
                text_widget.delete("1.0", "end")
                text_widget.insert("1.0", f"{num} is NOT a prime number.\n\nPrime numbers must be ≥ 2")
                return
            
            is_prime = True
            divisors = []
            
            for i in range(2, min(int(math.sqrt(num)) + 1, 100)):
                if num % i == 0:
                    is_prime = False
                    divisors.append(i)
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Number: {num:,}\n\n"
                f"Result: {'PRIME NUMBER ✓' if is_prime else 'NOT prime (composite) ✗'}\n\n"
                f"{'First few divisors: ' + str(divisors[:5]) if divisors else 'No divisors found (prime)'}\n\n"
                f"Checked up to: {min(int(math.sqrt(num)) + 1, num)}"
            )
        
        fields = ["Enter a number"]
        self._create_input_screen("🔔 Prime Number Checker", fields, compute, back_to=self._show_looping_programs_menu)
    
    def _palindrome_screen(self) -> None:
        """Palindrome checker"""
        def compute(entries, text_widget):
            text_val = self._get_entry_value(entries["Enter text or number"])
            
            if not text_val:
                raise ValueError("Please enter something to check")
            
            # Normalize: lowercase, remove spaces
            normalized = text_val.lower().replace(" ", "")
            reversed_text = normalized[::-1]
            is_palindrome = (normalized == reversed_text)
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Original: {text_val}\n"
                f"Normalized: {normalized}\n"
                f"Reversed: {reversed_text}\n\n"
                f"Result: {'PALINDROME ✓' if is_palindrome else 'NOT a palindrome ✗'}\n\n"
                f"Examples: radar, madam, 12321, A man a plan a canal Panama"
            )
        
        fields = ["Enter text or number"]
        self._create_input_screen("🔁 Palindrome Checker", fields, compute, back_to=self._show_looping_programs_menu)
    
    def _perfect_number_screen(self) -> None:
        """Perfect number checker"""
        def compute(entries, text_widget):
            num_val = self._get_entry_value(entries["Enter a number"])
            valid, num = validate_integer(num_val, allow_negative=False)
            
            if not valid or num < 1:
                raise ValueError("Please enter a positive integer")
            
            if num > 100000:
                text_widget.delete("1.0", "end")
                text_widget.insert("1.0", "Number too large (max: 100,000)\n\nKnown perfect numbers:\n6, 28, 496, 8128")
                return
            
            divisors = []
            sum_divisors = 0
            
            for i in range(1, int(math.sqrt(num)) + 1):
                if num % i == 0:
                    if i < num:
                        divisors.append(i)
                        sum_divisors += i
                    if i != num // i and num // i < num:
                        divisors.append(num // i)
                        sum_divisors += num // i
            
            divisors.sort()
            is_perfect = (sum_divisors == num)
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"Number: {num:,}\n\n"
                f"Divisors: {divisors}\n"
                f"Sum of divisors: {sum_divisors:,}\n\n"
                f"Result: {'PERFECT NUMBER ✓' if is_perfect else 'NOT a perfect number ✗'}\n\n"
                f"Known perfect numbers: 6, 28, 496, 8128, 33550336"
            )
        
        fields = ["Enter a number"]
        self._create_input_screen("🔷 Perfect Number Checker", fields, compute, back_to=self._show_looping_programs_menu)
    
    # =============================
    # LIST PROGRAMS
    # =============================
    def _list_biggest_screen(self) -> None:
        """Find biggest element in list"""
        def compute(entries, text_widget):
            nums_val = self._get_entry_value(entries["Enter numbers (space-separated)"])
            
            try:
                nums = [int(x.strip()) for x in nums_val.split() if x.strip()]
            except ValueError:
                raise ValueError("Please enter valid integers separated by spaces")
            
            if not nums:
                raise ValueError("Please enter at least one number")
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"List: {nums}\n\n"
                f"Length: {len(nums)}\n"
                f"Biggest: {max(nums)}\n"
                f"Smallest: {min(nums)}\n"
                f"Range: {max(nums) - min(nums)}"
            )
        
        fields = ["Enter numbers (space-separated)"]
        self._create_input_screen("🏔️ Find Biggest Element", fields, compute, back_to=self._show_list_programs_menu)
    
    def _list_sum_screen(self) -> None:
        """Sum of all elements"""
        def compute(entries, text_widget):
            nums_val = self._get_entry_value(entries["Enter numbers (space-separated)"])
            
            try:
                nums = [int(x.strip()) for x in nums_val.split() if x.strip()]
            except ValueError:
                raise ValueError("Please enter valid integers separated by spaces")
            
            if not nums:
                raise ValueError("Please enter at least one number")
            
            total = sum(nums)
            avg = total / len(nums)
            
            text_widget.delete("1.0", "end")
            text_widget.insert("1.0",
                f"List: {nums}\n\n"
                f"Count: {len(nums)}\n"
                f"Sum: {total:,}\n"
                f"Average: {avg:.2f}\n"
                f"Max: {max(nums)}\n"
                f"Min: {min(nums)}"
            )
        
        fields = ["Enter numbers (space-separated)"]
        self._create_input_screen("➕ Sum of All Elements", fields, compute, back_to=self._show_list_programs_menu)
    
    def _list_factorial_screen(self) -> None:
        """Factorial of each element"""
        def compute(entries, text_widget):
            nums_val = self._get_entry_value(entries["Enter numbers (space-separated)"])
            
            try:
                nums = [int(x.strip()) for x in nums_val.split() if x.strip()]
            except ValueError:
                raise ValueError("Please enter valid integers separated by spaces")
            
            if not nums:
                raise ValueError("Please enter at least one number")
            
            results = []
            for n in nums:
                if n < 0:
                    results.append("undefined")
                elif n > 170:
                    results.append("too large")
                else:
                    try:
                        results.append(f"{math.factorial(n):,}")
                    except Exception:
                        results.append("error")
            
            text_widget.delete("1.0", "end")
            output = "FACTORIAL RESULTS\n\n"
            for i, n in enumerate(nums):
                output += f"{n}! = {results[i]}\n"
            
            text_widget.insert("1.0", output)
        
        fields = ["Enter numbers (space-separated)"]
        self._create_input_screen("🔢 Factorial of Each Element", fields, compute, bigger=True, back_to=self._show_list_programs_menu)

# =============================
# APPLICATION ENTRY POINT
# =============================
def main():
    """Main entry point"""
    try:
        root = ctk.CTk()
        app = UtilitySuiteCTK(root)
        root.mainloop()
    except Exception as e:
        print(f"Fatal error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()