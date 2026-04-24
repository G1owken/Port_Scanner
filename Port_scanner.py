import socket
import customtkinter as ctk
from concurrent.futures import ThreadPoolExecutor
import threading

def scan_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1.5)
    result = s.connect_ex((host, port))
    s.close()
    return result == 0

def start_scan():
    host = entry.get()
    if not host:
        return

    for widget in table_frame.winfo_children():
        widget.destroy()

    ctk.CTkLabel(table_frame, text="Порт", width=100, font=("Arial", 13, "bold")).grid(row=0, column=0, padx=5, pady=2)
    ctk.CTkLabel(table_frame, text="Сервис", width=200, font=("Arial", 13, "bold")).grid(row=0, column=1, padx=5, pady=2)

    progress.set(0)
    button.configure(state="disabled")

    def run():
        total = 1024
        done = 0

        def check(port):
            nonlocal done
            if scan_port(host, port):
                try:
                    service = socket.getservbyport(port)
                except:
                    service = "unknown"
                row = len(table_frame.winfo_children()) // 2 + 1
                ctk.CTkLabel(table_frame, text=str(port), width=100).grid(row=row, column=0, padx=5, pady=2)
                ctk.CTkLabel(table_frame, text=service, width=200).grid(row=row, column=1, padx=5, pady=2)
            done += 1
            progress.set(done / total)

        with ThreadPoolExecutor(max_workers=100) as ex:
            ex.map(check, range(1, 1025))

        button.configure(state="normal")

    threading.Thread(target=run, daemon=True).start()

app = ctk.CTk()
app.title("Port Scanner")
app.geometry("500x600")

entry = ctk.CTkEntry(app, placeholder_text="Введите хост", width=300)
entry.pack(pady=20)

button = ctk.CTkButton(app, text="Сканировать", command=start_scan)
button.pack(pady=10)

progress = ctk.CTkProgressBar(app, width=300)
progress.set(0)
progress.pack(pady=10)

table_frame = ctk.CTkScrollableFrame(app, width=400, height=350)
table_frame.pack(pady=10)

app.mainloop()