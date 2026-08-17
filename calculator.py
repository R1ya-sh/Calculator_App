import customtkinter as ctk
import ctypes
from ctypes import wintypes

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
root = ctk.CTk()          # Creates the main application window.
root.title("Cozy Calculator🌼")   # window title shown at top
root.geometry("380x620")
root.resizable(False, False) #no resizing allowed by dragging the edges of the window
root.configure(fg_color="#E3C78F")   #window's bg

def set_title_bar_color(window, rgb_color):
    """
    Changes the Windows title bar color.

    rgb_color should be a tuple:
    (R, G, B)

    Example:
    (227,199,143)
    """

    # Update the window first so it has a valid handle
    window.update_idletasks()

    hwnd = ctypes.windll.user32.GetParent(window.winfo_id())

    DWMWA_CAPTION_COLOR = 35

    color = (
        rgb_color[2] << 16 |
        rgb_color[1] << 8 |
        rgb_color[0]
    )

    color = ctypes.c_int(color)

    ctypes.windll.dwmapi.DwmSetWindowAttribute(
        hwnd,
        DWMWA_CAPTION_COLOR,
        ctypes.byref(color),
        ctypes.sizeof(color)
    )
set_title_bar_color(root, (50,35,25))

def set_title_text_color(window, rgb_color):

    window.update_idletasks()

    hwnd = ctypes.windll.user32.GetParent(window.winfo_id())

    DWMWA_TEXT_COLOR = 36

    color = (
        rgb_color[2] << 16 |
        rgb_color[1] << 8 |
        rgb_color[0]
    )

    color = ctypes.c_int(color)

    ctypes.windll.dwmapi.DwmSetWindowAttribute(
        hwnd,
        DWMWA_TEXT_COLOR,
        ctypes.byref(color),
        ctypes.sizeof(color)
    )

set_title_text_color(root, (227,199,143))

entry_font = ctk.CTkFont(
    family="Nunito",
    size=24,
    weight="bold"
)

display = ctk.CTkEntry(          #parent widget
    root,
    font=entry_font,
    corner_radius=30,
    fg_color="#F5E4C7",
    text_color="#5A4633",
    border_width=0,
    justify="right",
    height = 70,
)

display.pack(
    pady=20,    #Adds 20 pixels of vertical space above and below the display.
    padx=20,    # adds 20 pxl of space on left and right
  #  ipady=60,   internal vertical padding
    fill = "x"  #stretch the display horizontal to fill available space
)

def press(value):       #Adds the button that the user clicked to the calculator display.
    current = display.get()     # Reads the current text from the Entry widget.
    display.delete(0,"end")        #Deletes everything currently inside the Entry. | 0 means start deleting from the first character. | tk.END means continue deleting until the end.
    display.insert(0,current + str(value))        #Inserts the old text plus the newly clicked button.

def clear():    #removes everything from the display
    display.delete(0,"end")

def backspace():
    current = display.get()
    display.delete(0,"end")
    display.insert(0,current[:-1])      #insert everything except the last char

def calculate():
    try:
        expression = display.get()
        result = eval(expression)
        if isinstance(result, float) and result.is_integer():
            result=int(result)                                # Convert 40.0 → 40
        display.delete(0,"end")        #clears the old eqn
        display.insert(0,result)
    except Exception:
        display.delete(0,"end")        #clears the display if something went wrong
        display.insert(0,"Error")


button_frame = ctk.CTkFrame(        
    root,                   #frame is placed inside the main window,
    fg_color="#F5E4C7",
    corner_radius=30
)
button_frame.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True          # Expand to use remaining window space.
)

button_font = ctk.CTkFont(
    family="Nunito",
    size=16,
    weight="bold"
)

buttons=[
    ["7", "8", "9", "←"],

    ["4", "5", "6", "+"],

    ["1", "2", "3", "-"],

    [".", "0", "C", "*"],

    ["=", "/", "", ""]
]

for row in range(len(buttons)):
    for column in range(len(buttons[row])):
        text=buttons[row][column]

        if text=="":
            continue

        bg_color = "#A55B0B"

        if text in ["+", "-", "*", "/"]:
            bg_color = "#563C25"
        
        if text=="=":
            bg_color="#311B0A"
        
        if text in ["C", "←"]:
            bg_color = "#311B0A"

        if text=="=":
            command = calculate
        elif text == "C":
            command = clear
        elif text == "←":
            command = backspace
        else:
            command=lambda value= text:press(value)

        button = ctk.CTkButton(
            button_frame,
            text=text,
            font=button_font,
            corner_radius=20,
            height=58,
            fg_color=bg_color,
            hover_color="#9B6A43",
            text_color="white",
            command=command
        )

        if text == "=":
            button.grid(
                row=row,
                column=column,
                columnspan=3,
                padx=6,
                pady=6,
                sticky="nsew"
            )

        elif text == "/":
            button.grid(
                row=row,
                column=3,
                padx=6,
                pady=6,
                sticky="nsew"
            )

        else:
            button.grid(
                row=row,
                column=column,
                padx=6,
                pady=6,
                sticky="nsew"
            )


for row in range(5):
    button_frame.rowconfigure(row,weight=1)

for column in range(4):
    button_frame.columnconfigure(column,weight=1)


def keyboard_input(event):      #handles keyboard presses
    key=event.keysym        #gets the symbolic name of the key

    if key in [
        "0","1","2","3","4",
        "5","6","7","8","9"
    ]:
        press(key)
    
    elif key == "period":
        press(".")
    
    elif key in [
        "plus",
        "KP_Add"
    ]:
        press("+")
    
    elif key in [
        "asterisk",
        "KP_Multiply"
    ]:
        press("*")

    elif key in[
        "slash",
        "KP_Divide"
    ]:
        press("/")

    elif key in [
        "Return",
        "KP_Enter"
    ]:
        calculate()

    elif key in [
    "minus",
    "KP_Subtract"
    ]:
        press("-")

    elif key == "BackSpace":
        backspace()

    elif key == "Escape":
        clear()

root.bind("<Key>", keyboard_input)





root.mainloop() #Starts Tkinter's event loop. | This continuously waits for user actions like clicks and key presses. | Without this line the window closes immediately
