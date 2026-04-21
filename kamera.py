import cv2
import time
from threading import Thread
import tkinter.messagebox as msg
import customtkinter as ctk
import winsound

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

def format_time(sec):
    m = sec // 60
    s = sec % 60
    return f"{m:02}:{s:02}"

# Variabel global
running = False
start_time = None
total_time = 0
target_time = 0
paused = False

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ================= CAMERA =================
def start_camera():
    global running, start_time, total_time, paused

    cap = cv2.VideoCapture(0)

    while running:
        if paused:
            time.sleep(0.1)
            continue

        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        # status
        if len(faces) > 0:
            label_status.configure(text="Reading...", text_color="green")
            if start_time is None:
                start_time = time.time()
        else:
            label_status.configure(text="Paused", text_color="red")
            if start_time is not None:
                total_time += time.time() - start_time
                start_time = None

        # hitung waktu
        elapsed = total_time
        if start_time is not None:
            elapsed += time.time() - start_time

        remaining = max(0, target_time - int(elapsed))

        # tampilkan di kamera
        cv2.putText(frame, f"Sisa: {format_time(remaining)}",
                    (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0,255,0), 2)

        cv2.imshow("Reading Timer", frame)

        # update GUI
        label_timer.configure(text=format_time(remaining))
        progress.set(elapsed / target_time if target_time > 0 else 0)
        

        # selesai
        if remaining <= 0:
            winsound.Beep(1000, 5000)
            msg.showinfo("Selesai", "Waktu membaca habis!")

            running = False
            paused = False
            main_button.configure(text="Start", fg_color="#3498db")
            label_status.configure(text="Idle", text_color="gray")

            break

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
    running = False

# ================= ANIMATION =================
def animate_button():
    current_color = main_button.cget("fg_color")
    main_button.configure(fg_color="#1abc9c")
    root.after(100, lambda: main_button.configure(fg_color=current_color))


# ================= TOGGLE BUTTON =================
def toggle_timer():
    global running, paused, start_time, total_time, target_time

    animate_button()  # 🔥 animasi klik

    # START
    if not running:
        try:
            target_time = int(entry.get())
        except:
            msg.showerror("Error", "Masukkan angka dulu beb 😤")
            return

        total_time = 0
        start_time = None
        running = True
        paused = False

        Thread(target=start_camera).start()

        main_button.configure(text="Pause", fg_color="#f39c12")
        entry.delete(0, "end")  # 🔥 bersihin input

    # PAUSE / RESUME
    else:
        paused = not paused

        if paused:
            main_button.configure(text="Resume", fg_color="#2ecc71")
            label_status.configure(text="Paused (Manual)", text_color="yellow")
        else:
            main_button.configure(text="Pause", fg_color="#f39c12")
            label_status.configure(text="Reading...", text_color="green")


# ================= GUI =================
root = ctk.CTk()
root.title("Reading Timer")
root.geometry("600x550")

# container utama
main_frame = ctk.CTkFrame(root, corner_radius=20)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

# title
ctk.CTkLabel(main_frame, text="Reading Timer", font=("Segoe UI", 20, "bold")).pack(pady=10)

# ===== TIMER CARDS =====
def create_timer_card(parent, text, seconds):
    frame = ctk.CTkFrame(parent, corner_radius=20, fg_color="#2b2b2b")
    frame.grid_propagate(False)

    ctk.CTkLabel(frame, text=text).pack(anchor="nw", padx=10, pady=5)
    ctk.CTkLabel(frame, text=format_time(seconds), font=("Segoe UI", 20)).pack(expand=True)

    ctk.CTkButton(
        frame,
        text="▶",
        width=50,
        height=50,
        corner_radius=25,
        fg_color="#3a7ebf",
        hover_color="#5599ff",
        command=lambda: entry.insert(0, str(seconds))
    ).pack(pady=5)

    return frame


frame_cards = ctk.CTkFrame(main_frame)
frame_cards.pack(pady=10)

create_timer_card(frame_cards, "1 min", 60).grid(row=0, column=0, padx=10)
create_timer_card(frame_cards, "3 min", 180).grid(row=0, column=1, padx=10)
create_timer_card(frame_cards, "5 min", 300).grid(row=0, column=2, padx=10)
create_timer_card(frame_cards, "10 min", 600).grid(row=0, column=3, padx=10)

# ===== INPUT =====
ctk.CTkLabel(main_frame, text="Masukkan waktu (detik)").pack(pady=5)

entry = ctk.CTkEntry(main_frame, width=250, placeholder_text="contoh: 120")
entry.pack(pady=5)

# ===== BUTTON =====
frame_buttons = ctk.CTkFrame(main_frame)
frame_buttons.pack(pady=10)

main_button = ctk.CTkButton(
    frame_buttons,
    text="Start",
    command=toggle_timer,
    corner_radius=20,
    height=45,
    font=("Segoe UI", 14, "bold"),
    fg_color="#3498db"
)
main_button.grid(row=0, column=0, padx=10)

# ===== TIMER DISPLAY =====
label_timer = ctk.CTkLabel(main_frame, text="00:00", font=("Segoe UI", 40, "bold"))
label_timer.pack(pady=10)

label_status = ctk.CTkLabel(main_frame, text="Idle", font=("Segoe UI", 14))
label_status.pack()

# ===== PROGRESS BAR =====
progress = ctk.CTkProgressBar(main_frame, width=250)
progress.pack(pady=10)
progress.set(0)

root.mainloop()