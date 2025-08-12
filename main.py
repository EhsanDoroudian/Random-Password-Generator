import tkinter as tk
from tkinter import ttk
import subprocess
import sys
from generate_password_functions import *
from errors import LengthLimitError

class PasswordGeneratorApp:
    def __init__(self):
        self.window = tk.Tk()
        self.style = ttk.Style()

        self.window.resizable(False, False)
        self.window.title("Password Generation")
        self.window.geometry("600x500")
        self.default_setting_dict = {
            "UpperCase": True,
            "LowerCase": False,
            "Number": True,
            "Symbol": True,
            "Space": False
        }

        # Initialize UI elements
        self.label_features_list = [
            {"text": "UpperCase:"},
            {"text": "LowerCase:"},
            {"text": "Number:"},
            {"text": "Symbol:"},
            {"text": "Space:"},
            {"text": "Length:"},
            {"text": "Random_Password:"}
        ]

        self.label_created_list = []
        self.setup_labels()

        self.yes_button_commands = [
            {"command": lambda: self.update_setting("UpperCase", True)},
            {"command": lambda: self.update_setting("LowerCase", True)},
            {"command": lambda: self.update_setting("Number", True)},
            {"command": lambda: self.update_setting("Symbol", True)},
            {"command": lambda: self.update_setting("Space", True)},
        ]

        self.no_button_commands = [
            {"command": lambda: self.update_setting("UpperCase", False)},
            {"command": lambda: self.update_setting("LowerCase", False)},
            {"command": lambda: self.update_setting("Number", False)},
            {"command": lambda: self.update_setting("Symbol", False)},
            {"command": lambda: self.update_setting("Space", False)},
        ]

        self.yes_btn_list = []
        self.no_btn_list = []

        self.create_buttons()

        # Add an entry for length
        self.length_ent = ttk.Entry(self.window, width=20)
        self.length_ent.insert(0, "8")  # Set default length
        self.length_ent.grid(row=5, column=5, columnspan=20)

        self.random_password_txt = self.setup_text_widget()
        self.default_label_list = self.create_default_labels()

        # Buttons next to the reset button
        self.run_btn = self.create_run_button()
        self.quit_btn = self.create_quit_button()
        self.restart_btn = self.create_restart_button()

        # Bind keyboard shortcuts
        self.bind_shortcuts()
        
        # Add simple status label
        self.status_label = tk.Label(
            self.window, 
            text="Ready to generate password", 
            font=('calibre', 9),
            fg="blue"
        )
        self.status_label.grid(row=7, column=0, columnspan=35, pady=5)

    def update_setting(self, key, value):
        """Update setting and provide visual feedback"""
        self.default_setting_dict[key] = value
        self.update_status(f"{key} set to {'On' if value else 'Off'}")
        self.update_labels([option for option in self.default_setting_dict if self.default_setting_dict[option]])

    def update_status(self, message):
        """Update status bar message"""
        self.status_label.config(text=message)
        # Clear status after 3 seconds
        self.window.after(3000, lambda: self.status_label.config(text="Ready to generate password"))

    def setup_labels(self):
        row_num = 0
        for label_obj in self.label_features_list:
            label_created = tk.Label(
                master=self.window,
                height=3,
                width=18,
                font=('calibre', 10, 'bold'),
                text=label_obj['text']
            )
            self.label_created_list.append(label_created)
            label_created.grid(row=row_num, column=0, columnspan=5)
            row_num += 1

    def create_buttons(self):
        row_num = 0
        for yes_btn in self.yes_button_commands:
            btn = tk.Button(
                master=self.window,
                text='yes',
                width=8,
                height=1,
                fg="blue",
                command=yes_btn["command"]
            )
            btn.grid(row=row_num, column=5, columnspan=15)
            self.yes_btn_list.append(btn)
            row_num += 1

        row_num = 0
        for no_btn in self.no_button_commands:
            btn = tk.Button(
                master=self.window,
                text='no',
                width=8,
                height=1,
                fg="blue",
                command=no_btn['command']
            )
            btn.grid(row=row_num, column=20, columnspan=5)
            self.no_btn_list.append(btn)
            row_num += 1

    def setup_text_widget(self):
        text_widget = tk.Text(
            master=self.window,
            height=2,
            width=30,
            bg="white",
            borderwidth=1,
            relief=tk.SUNKEN,
            font=('monospace', 10)
        )
        text_widget.grid(row=6, column=5, columnspan=20)
        text_widget.config(state=tk.DISABLED)
        return text_widget

    def create_default_labels(self):
        default_label_features = [
            {"text": "Default ==> Yes"},
            {"text": "Default ==> No"},
            {"text": "Default ==> Yes"},
            {"text": "Default ==> Yes"},
            {"text": "Default ==> No"},
            {"text": "Default ==> 8"},
        ]

        row_num = 0
        label_list = []
        for label_obj in default_label_features:
            lbl = tk.Label(
                master=self.window,
                height=3,
                width=20,
                text=label_obj['text'],
                font=('calibre', 10, 'bold')
            )
            lbl.grid(row=row_num, column=30, columnspan=10)
            label_list.append(lbl)
            row_num += 1
        return label_list

    def create_run_button(self):

        self.style.theme_use('default')


        self.style.configure(
            "Run.TButton",
            foreground="#009ACD",     # Light blue text
            background="#E0E0E0",     # Light gray background
            padding=5
        )
        self.style.map(
            "Run.TButton", 
            background=[('active', '#87CEEB')]  # Active state background (light blue)
        )
        
        return ttk.Button(
            master=self.window,
            width=4,
            style="Run.TButton",
            text="run",
            command=self.generate_random_password_gui
        )

    def create_quit_button(self):
        self.style.configure(
            "Quit.TButton",
            foreground="red",          # Red text
            background="#FFCCCC",      # Light red background
            padding=5
        )
        self.style.map(
            "Quit.TButton",
            background=[('active', '#FF6666')]  # Active state background (darker red)
        )
        
        return ttk.Button(
            master=self.window,
            width=4,
            text="quit",
            style="Quit.TButton",
            command=self.quit_application
        )

    def create_restart_button(self):
        self.style.configure(
            "Restart.TButton",
            foreground="blue",         # Blue text
            background="#CCFFFF",      # Light blue background
            padding=5
        )
        self.style.map(
            "Restart.TButton",
            background=[('active', '#66CCFF')]  # Active state background (darker blue)
        )
        return ttk.Button(
        master=self.window,
        width=4,
        text="reset",
        style="Restart.TButton",
        command=self.restart_program
        )

    def place_buttons(self):
        # Position buttons next to the Random_Password text area with less spacing
        self.run_btn.grid(row=6, column=25, columnspan=6, padx=2, pady=5)
        self.restart_btn.grid(row=6, column=31, columnspan=6, padx=2, pady=5)
        self.quit_btn.grid(row=6, column=37, columnspan=6, padx=2, pady=5)

    def bind_shortcuts(self):
        self.window.bind("<Return>", self.generate_random_password_gui)
        self.window.bind("<q>", lambda e: self.quit_application())
        self.window.bind("<r>", self.restart_program)

    def generate_random_password_gui(self, event=None):
        on_options = [option for option in self.default_setting_dict if self.default_setting_dict[option]]
        
        if not on_options:
            self.status_label.config(text="Please select at least one character type!", fg="red")
            return
            
        try:
            length = self.length_ent.get().strip()
            if not length:
                length = "8"
            
            length_int = int(length)
            if length_int > 20 or length_int < 4:
                self.status_label.config(text="Length must be 4 to 20 characters!", fg="red")
                return
                
            result = generate_random_password(on_options, length_int)
            
        except ValueError:
            self.status_label.config(text="Please enter a valid number!", fg="red")
            return
        except LengthLimitError:
            self.status_label.config(text="Length: 4 to 20", fg="red")
            return

        self.update_labels(on_options)
        self.save_password(result)
        self.display_message(result)
        self.status_label.config(text=f"Password generated! Length: {length_int}", fg="green")

    def update_labels(self, on_options):
        for i, label in enumerate(self.label_created_list[:-2]):  # Exclude length and password labels
            option_name = list(self.default_setting_dict.keys())[i]
            if option_name in on_options:
                label.config(fg='green')
            else:
                label.config(fg='red')

    def save_password(self, result):
        try:
            with open("passwords.txt", 'a') as file:
                from datetime import datetime
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"\n{timestamp}: {result}\n")
                file.write("-" * 50 + "\n")
        except Exception as e:
            self.update_status(f"Warning: Could not save password to file")

    def display_message(self, message):
        self.random_password_txt.config(state=tk.NORMAL)
        self.random_password_txt.delete(1.0, tk.END)
        self.random_password_txt.insert(tk.END, message)
        self.random_password_txt.config(state=tk.DISABLED)
        
        # Highlight the password text
        self.random_password_txt.tag_configure("highlight", background="yellow")
        self.random_password_txt.config(state=tk.NORMAL)
        self.random_password_txt.tag_add("highlight", "1.0", "end")
        self.random_password_txt.config(state=tk.DISABLED)

    def quit_application(self):
        """Safely quit the application"""
        self.window.quit()
        self.window.destroy()

    def restart_program(self, event=None):
        try:
            subprocess.Popen([sys.executable] + sys.argv)
            self.window.quit()
            self.window.destroy()
        except Exception as e:
            print(f"Error restarting the program: {e}")

    def run(self):
        self.place_buttons()
        self.window.mainloop()


# Instantiate and run the app
if __name__ == "__main__":
    app = PasswordGeneratorApp()
    app.run()