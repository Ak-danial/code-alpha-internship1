from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyttsx3

# ----------------------------
# Text To Speech Engine
# ----------------------------
engine = pyttsx3.init()

# ----------------------------R
# Language Dictionary
# ----------------------------
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Arabic": "ar",
    "Urdu": "ur",
    "Punjabi": "pa",
    "Tamil": "ta",
    "Telugu": "te",
    "Gujarati": "gu",
    "Marathi": "mr",
    "Bengali": "bn"
}

# ----------------------------
# Translate Function
# ----------------------------
def translate_text():
    text = input_text.get("1.0", END).strip()

    if text == "":
        messagebox.showerror("Error", "Please enter some text.")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror("Translation Error", str(e))


# ----------------------------
# Copy Function
# ----------------------------
def copy_text():
    translated = output_text.get("1.0", END)

    if translated.strip() == "":
        return

    root.clipboard_clear()
    root.clipboard_append(translated)
    messagebox.showinfo("Copied", "Translated text copied.")


# ----------------------------
# Speak Function
# ----------------------------
def speak_text():
    translated = output_text.get("1.0", END)

    if translated.strip() == "":
        return

    engine.say(translated)
    engine.runAndWait()


# ----------------------------
# GUI
# ----------------------------
root = Tk()
root.title("Language Translation Tool")
root.geometry("850x600")
root.configure(bg="#453B54")

title = Label(
    root,
    text="🌍 Language Translation Tool",
    font=("Arial", 22, "bold"),
    # bg="#EAF6F6",
    bg="#CECBD2",
    fg="blue"
)
title.pack(pady=10)

# ----------------------------
# Source Language
# ----------------------------
frame1 = Frame(root, bg="#453B54")
frame1.pack(pady=5)

Label(
    frame1,
    text="Source Language",
    font=("Arial", 12, "bold"),
    bg="#ADAFAB"
).grid(row=0, column=0, padx=10)

source_lang = ttk.Combobox(
    frame1,
    values=list(languages.keys()),
    width=20,
    state="readonly"
)
source_lang.current(0)
source_lang.grid(row=0, column=1)

Label(
    frame1,
    text="Target Language",
    font=("Arial", 12, "bold"),
    bg="#ADAFAB"
).grid(row=0, column=2, padx=20)

target_lang = ttk.Combobox(
    frame1,
    values=list(languages.keys()),
    width=20,
    state="readonly"
)
target_lang.current(1)
target_lang.grid(row=0, column=3)

# ----------------------------
# Input Text
# ----------------------------
Label(
    root,
    text="Enter Text",
    font=("Arial", 14, "bold"),
    bg="#EAFCE1"
).pack()

input_text = Text(
    root,
    height=10,
    width=80,
    font=("Arial", 12)
)
input_text.pack(pady=5)

# ----------------------------
# Translate Button
# ----------------------------
Button(
    root,
    text="Translate",
    font=("Arial", 14, "bold"),
    bg="#4F363B",
    fg="white",
    command=translate_text
).pack(pady=10)

# ----------------------------
# Output Text
# ----------------------------
Label(
    root,
    text="Translated Text",
    font=("Arial", 14, "bold"),
    bg="#EAFCE1"
).pack()

output_text = Text(
    root,
    height=10,
    width=80,
    font=("Arial", 12)
)
output_text.pack(pady=5)

# ----------------------------
# Buttons
# ----------------------------
button_frame = Frame(root, bg="#453B54")
button_frame.pack(pady=10)

Button(
    button_frame,
    text="Copy",
    font=("Arial", 12, "bold"),
    bg="#144646",
    fg="white",
    width=12,
    command=copy_text
).grid(row=0, column=0, padx=15)

Button(
    button_frame,
    text="Speak",
    font=("Arial", 12, "bold"),
    bg="#355F17",
    fg="white",
    width=12,
    command=speak_text
).grid(row=0, column=1, padx=15)

Button(
    button_frame,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="#5A1E3A",
    fg="white",
    width=12,
    command=root.destroy
).grid(row=0, column=2, padx=15)

root.mainloop()