# Turnout buttons: runs on the PC, controls turnout_servo_test.py on the ESP32.
# In Thonny, choose "Local Python 3" at the bottom right, then press F5.

import json
import re
import time
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, simpledialog

import serial
from serial.tools import list_ports

PORT = "COM6"
SCRIPT = "turnout_servo_test.py"    # Already saved on the ESP32.
SETTINGS_FILE = Path.home() / "turnout_settings.json"    # Your added settings, kept on the PC.


class TurnoutWindow:
    def __init__(self, root, port):
        self.root = root
        self.port = port
        self.text = ""
        self.queue = []
        self.ready = False          # True when the ESP32 is waiting for a command.
        self.started = False
        self.buttons = []
        self.setting_buttons = []
        self.position = None
        try:
            self.settings = json.loads(SETTINGS_FILE.read_text())
        except (OSError, ValueError):
            self.settings = {}

        root.title("Turnout servo")
        self.status = tk.Label(root, text="Connecting...", font=("Arial", 14), width=38, pady=10)
        self.status.grid(row=0, column=0, columnspan=4)

        self.add("<< -50", 1, 0, "-----")
        self.add("< -10", 1, 1, "-")
        self.add("+10 >", 1, 2, "+")
        self.add("+50 >>", 1, 3, "+++++")
        self.add("Save as CLOSED", 2, 0, "[", 2, "#cfe8cf")
        self.add("Save as THROWN", 2, 2, "]", 2, "#f6d9b8")
        self.add("Go to CLOSED", 3, 0, "c", 2)
        self.add("Go to THROWN", 3, 2, "t", 2)
        self.add("Centre", 4, 0, "m", 2)
        self.add("Cycle 20 moves", 4, 2, "a", 2)
        self.add("Add setting (save this position with a name)", 5, 0, None, 4, "#cfe0f5")
        self.buttons[-1].config(command=self.add_setting)
        tk.Button(root, text="STOP", command=self.stop, font=("Arial", 13, "bold"),
                  bg="#d9534f", fg="white").grid(row=6, column=0, columnspan=4, sticky="ew", padx=4, pady=4)
        self.frame = tk.Frame(root)
        self.frame.grid(row=7, column=0, columnspan=4, sticky="ew")
        self.frame.columnconfigure(0, weight=1)
        self.show_settings()

        root.protocol("WM_DELETE_WINDOW", self.close)
        self.port.write(b"\r\x03\x03")     # Stop anything already running.
        self.deadline = time.time() + 10
        self.poll()

    def add(self, label, row, column, commands, span=1, colour=None):
        button = tk.Button(self.root, text=label, font=("Arial", 13), height=2, state="disabled",
                           command=lambda: self.send(commands))
        if colour:
            button.config(bg=colour)
        button.grid(row=row, column=column, columnspan=span, sticky="ew", padx=4, pady=4)
        self.buttons.append(button)

    def show_settings(self):
        for child in self.frame.winfo_children():
            child.destroy()
        self.setting_buttons = []
        for row, (name, us) in enumerate(self.settings.items()):
            go = tk.Button(self.frame, text="%s (%d us)" % (name, us), font=("Arial", 13),
                           state="normal" if self.ready else "disabled",
                           command=lambda us=us: self.send([str(us)]))
            go.grid(row=row, column=0, sticky="ew", padx=4, pady=2)
            tk.Button(self.frame, text="Delete", command=lambda name=name: self.delete_setting(name)
                      ).grid(row=row, column=1, padx=4)
            self.setting_buttons.append(go)

    def add_setting(self):
        us = self.position
        name = simpledialog.askstring("Add setting", "Name for %d us:" % us, parent=self.root)
        if name and name.strip():
            self.settings[name.strip()] = us
            self.save_settings()

    def delete_setting(self, name):
        if messagebox.askyesno("Delete setting", "Delete %s?" % name, parent=self.root):
            del self.settings[name]
            self.save_settings()

    def save_settings(self):
        SETTINGS_FILE.write_text(json.dumps(self.settings, indent=2))
        self.show_settings()

    def send(self, commands):
        self.queue.extend(commands)
        self.next_command()

    def next_command(self):
        if self.ready and self.queue:
            self.ready = False
            self.port.write(self.queue.pop(0).encode() + b"\r")
        state = "normal" if self.ready else "disabled"
        for button in self.buttons + self.setting_buttons:
            button.config(state=state)

    def stop(self):
        self.queue.clear()
        if self.started and not self.ready:
            self.started = False    # If this ends the script, start it again.
            self.port.write(b"\x03")

    def poll(self):
        try:
            self.text += self.port.read(self.port.in_waiting).decode("utf-8", "replace")
        except serial.SerialException:
            self.status.config(text="ESP32 disconnected. Close this window.")
            return
        self.handle_text()
        if self.deadline and time.time() > self.deadline:
            self.deadline = None
            self.status.config(text="No answer. Close this, press EN, try again.")
        self.root.after(30, self.poll)

    def handle_text(self):
        while "\n" in self.text:
            line, self.text = self.text.split("\n", 1)
            line = line.strip()
            match = re.search(r"At (\d+) us", line)
            if match:
                self.position = int(match.group(1))
            if "At " in line or line.startswith(("Saved", "Cycling")):
                self.status.config(text=line)
            elif "Error:" in line and "Interrupt" not in line:
                self.deadline = None
                self.status.config(text=line)
        if self.text.endswith("turnout> "):
            self.text = ""
            self.deadline = None
            self.started = True
            self.ready = True
            self.next_command()
        elif self.text.endswith(">>> "):
            self.text = ""
            self.ready = False
            if not self.started:
                self.started = True
                self.root.after(300, self.start_script)
            elif self.deadline is None:
                self.status.config(text="Stopped. Close and run again.")
                self.next_command()

    def start_script(self):
        self.port.reset_input_buffer()
        self.text = ""
        self.port.write(("exec(open('%s').read())\r" % SCRIPT).encode())

    def close(self):
        try:
            self.port.write(b"q\r" if self.ready else b"\x03\x03")
            time.sleep(0.3)
            self.port.close()
        except serial.SerialException:
            pass
        self.root.destroy()


def open_port():
    port = serial.Serial()
    port.port = PORT
    port.baudrate = 115200
    port.timeout = 0
    port.dtr = False                # Do not reset the ESP32 when connecting.
    port.rts = False
    port.open()
    return port


def main():
    root = tk.Tk()
    try:
        port = open_port()
    except serial.SerialException as error:
        found = ", ".join(p.device for p in list_ports.comports()) or "none"
        root.withdraw()
        messagebox.showerror("Turnout servo", "Could not open %s.\nPorts found: %s\n\n%s" % (PORT, found, error))
        return
    TurnoutWindow(root, port)
    root.mainloop()


if __name__ == "__main__":
    main()
