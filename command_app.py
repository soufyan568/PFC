import tkinter as tk
from PIL import Image, ImageTk
import cv2

# =========================
# WINDOW
# =========================

root = tk.Tk()

root.title("ROV CONTROL PANEL")

root.geometry("1100x7000")

root.configure(bg="#d9d9d9")
# =========================
# SCROLLABLE MAIN AREA
# =========================

mainCanvas = tk.Canvas(
    root,
    bg="#d9d9d9",
    highlightthickness=0
)

mainCanvas.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar = tk.Scrollbar(
    root,
    orient="vertical",
    command=mainCanvas.yview
)

scrollbar.pack(
    side="right",
    fill="y"
)

mainCanvas.configure(
    yscrollcommand=scrollbar.set
)

# MAIN FRAME INSIDE CANVAS
mainFrame = tk.Frame(
    mainCanvas,
    bg="#d9d9d9"
)

mainCanvas.create_window(
    (0, 0),
    window=mainFrame,
    anchor="nw"
)

# AUTO UPDATE SCROLL REGION
def configure_scroll(event):

    mainCanvas.configure(
        scrollregion=mainCanvas.bbox("all")
    )

mainFrame.bind(
    "<Configure>",
    configure_scroll
)

# MOUSE WHEEL SUPPORT
def mouse_scroll(event):

    mainCanvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

mainCanvas.bind_all(
    "<MouseWheel>",
    mouse_scroll
)
# =========================
# STATES
# =========================

turbineState = False
stepperState = False
brushState = False
bladeState = False

# =========================
# FUNCTIONS
# =========================

def turbine_toggle():

    global turbineState

    turbineState = not turbineState

    if turbineState:
        turbineButton.config(bg="green", fg="white", text="ON")
    else:
        turbineButton.config(bg="red", fg="white", text="OFF")

def stepper_toggle():

    global stepperState

    stepperState = not stepperState

    if stepperState:
        stepperButton.config(bg="green", fg="white", text="ON")
    else:
        stepperButton.config(bg="red", fg="white", text="OFF")

def brush_toggle():

    global brushState

    brushState = not brushState

    if brushState:
        brushButton.config(bg="green", fg="white", text="ON")
    else:
        brushButton.config(bg="red", fg="white", text="OFF")

def blade_toggle():

    global bladeState

    bladeState = not bladeState

    if bladeState:
        bladeButton.config(bg="green", fg="white", text="ON")
    else:
        bladeButton.config(bg="red", fg="white", text="OFF")

# =========================
# CAMERA FUNCTION
# =========================

cap = cv2.VideoCapture(0)

def update_camera():

    ret, frame = cap.read()

    if ret:

        frame = cv2.resize(frame, (650, 400))

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        img = Image.fromarray(frame)

        imgtk = ImageTk.PhotoImage(image=img)

        cameraLabel.imgtk = imgtk

        cameraLabel.configure(image=imgtk)

    cameraLabel.after(10, update_camera)

# =========================
# CAMERA FRAME
# =========================

cameraFrame = tk.Frame(
    root,
    width=650,
    height=400,
    bg="black",
    relief="solid",
    bd=2
)

cameraFrame.place(x=20, y=16)

cameraLabel = tk.Label(cameraFrame)

cameraLabel.place(x=0, y=0)

# =========================
# COMMAND PRINT FRAME
# =========================
# =========================
# COMMAND FRAME
# =========================

commandFrame = tk.Frame(
    root,
    width=650,
    height=220,
    bg="#2b2b2b",
    relief="solid",
    bd=2
)

commandFrame.place(x=20, y=410)

# TITLE
commandTitle = tk.Label(
    commandFrame,
    text="SERIAL MONITOR",
    font=("Arial", 12, "bold"),
    bg="#2b2b2b",
    fg="white"
)

commandTitle.place(x=10, y=5)

# TEXT AREA
commandText = tk.Text(
    commandFrame,
    width=76,
    height=9,
    bg="black",
    fg="#00ff00",
    insertbackground="white",
    font=("Consolas", 11),
    relief="flat"
)

commandText.place(x=10, y=35)

# SCROLLBAR
scrollbar = tk.Scrollbar(commandFrame)

scrollbar.place(x=620, y=35, height=150)

commandText.config(yscrollcommand=scrollbar.set)

scrollbar.config(command=commandText.yview)

# INPUT FRAME
inputFrame = tk.Frame(
    commandFrame,
    bg="#2b2b2b"
)

inputFrame.place(x=10, y=190)

# INPUT BOX
commandEntry = tk.Entry(
    inputFrame,
    width=60,
    font=("Consolas", 11),
    bg="white"
)

commandEntry.grid(row=0, column=0, padx=5)

# SEND FUNCTION
def send_command():

    cmd = commandEntry.get()

    if cmd != "":

        commandText.insert(tk.END, ">> " + cmd + "\n")

        commandText.see(tk.END)

        commandEntry.delete(0, tk.END)

# SEND BUTTON
sendButton = tk.Button(
    inputFrame,
    text="SEND",
    width=10,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold"),
    command=send_command
)

sendButton.grid(row=0, column=1, padx=5)

# =========================
# RIGHT SIDE CONTROL PANEL
# =========================

rightPanel = tk.Frame(
    root,
    width=250,
    height=600,
    bg="#d9d9d9"
)

rightPanel.place(x=720, y=20)

# =========================
# TURBINE
# =========================

turbineLabel = tk.Label(
    rightPanel,
    text="TURBINE",
    width=15,
    height=2,
    font=("Arial", 14),
    relief="solid",
    bg="white"
)

turbineLabel.grid(row=0, column=0, padx=10, pady=20)

turbineButton = tk.Button(
    rightPanel,
    text="OFF",
    width=8,
    height=2,
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=turbine_toggle
)

turbineButton.grid(row=0, column=1, padx=10)

# =========================
# STEPPER
# =========================

stepperLabel = tk.Label(
    rightPanel,
    text="STEPPER",
    width=15,
    height=2,
    font=("Arial", 14),
    relief="solid",
    bg="white"
)

stepperLabel.grid(row=1, column=0, padx=10, pady=20)

stepperButton = tk.Button(
    rightPanel,
    text="OFF",
    width=8,
    height=2,
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=stepper_toggle
)

stepperButton.grid(row=1, column=1, padx=10)

# =========================
# BRUSHES
# =========================

brushLabel = tk.Label(
    rightPanel,
    text="BRUSHES",
    width=15,
    height=2,
    font=("Arial", 14),
    relief="solid",
    bg="white"
)

brushLabel.grid(row=2, column=0, padx=10, pady=20)

brushButton = tk.Button(
    rightPanel,
    text="OFF",
    width=8,
    height=2,
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=brush_toggle
)

brushButton.grid(row=2, column=1, padx=10)

# =========================
# BLADE
# =========================

bladeLabel = tk.Label(
    rightPanel,
    text="BLADE",
    width=15,
    height=2,
    font=("Arial", 14),
    relief="solid",
    bg="white"
)

bladeLabel.grid(row=3, column=0, padx=10, pady=20)

bladeButton = tk.Button(
    rightPanel,
    text="OFF",
    width=8,
    height=2,
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=blade_toggle
)

bladeButton.grid(row=3, column=1, padx=10)

# =========================
# START CAMERA
# =========================

update_camera()

# =========================
# START GUI
# =========================

root.mainloop()

# =========================
# RELEASE CAMERA
# =========================

cap.release()
cv2.destroyAllWindows()