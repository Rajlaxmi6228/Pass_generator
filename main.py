import customtkinter as ctk
import pyperclip
from password_logic import generate_password


# ---------------- APPEARANCE ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Password Generator")
app.geometry("750x720")
app.resizable(False, False)

BG_COLOR = "#14141F"
CARD_COLOR = "#20202E"
ACCENT_COLOR = "#8B5CF6"


# ---------------- MAIN CONTAINER ----------------

app.configure(fg_color=BG_COLOR)

card = ctk.CTkFrame(
    app,
    width=620,
    height=650,
    corner_radius=22,
    fg_color=CARD_COLOR
)

card.pack(pady=30, padx=40, fill="both", expand=True)
card.pack_propagate(False)


# ---------------- HEADING ----------------

heading = ctk.CTkLabel(
    card,
    text="PASSWORD GENERATOR",
    font=("Arial", 27, "bold"),
    text_color="#FFFFFF"
)
heading.pack(pady=(30, 5))

description = ctk.CTkLabel(
    card,
    text="Create strong and secure passwords",
    font=("Arial", 14),
    text_color="#A1A1AA"
)
description.pack(pady=(0, 25))


# ---------------- PASSWORD DISPLAY ----------------
password_visible = False

password_box = ctk.CTkEntry(
    card,
    width=490,
    height=48,
    font=("Consolas", 17),
    justify="center",
    placeholder_text="Your password will appear here",
    corner_radius=12,
    border_color=ACCENT_COLOR,
    show="*"
)

password_box.pack(pady=5)


# ---------------- PASSWORD STRENGTH ----------------

strength_label = ctk.CTkLabel(
    card,
    text="Password Strength: Not generated",
    font=("Arial", 13, "bold")
)

strength_label.pack(pady=(18, 5))

strength_bar = ctk.CTkProgressBar(
    card,
    width=350,
    height=10,
    progress_color="#22C55E"
)

strength_bar.set(0)
strength_bar.pack(pady=5)


# ---------------- PASSWORD LENGTH ----------------

length_label = ctk.CTkLabel(
    card,
    text="Password Length: 12",
    font=("Arial", 15, "bold")
)

length_label.pack(pady=(22, 5))


def update_length(value):
    length_label.configure(
        text=f"Password Length: {int(value)}"
    )


length_slider = ctk.CTkSlider(
    card,
    from_=8,
    to=64,
    number_of_steps=56,
    width=350,
    progress_color=ACCENT_COLOR,
    button_color=ACCENT_COLOR,
    command=update_length
)

length_slider.set(12)
length_slider.pack(pady=8)


# ---------------- CHARACTER OPTIONS ----------------

options_label = ctk.CTkLabel(
    card,
    text="PASSWORD OPTIONS",
    font=("Arial", 15, "bold")
)

options_label.pack(pady=(20, 10))


options_frame = ctk.CTkFrame(
    card,
    fg_color="transparent"
)

options_frame.pack(pady=5)


uppercase_switch = ctk.CTkSwitch(
    options_frame,
    text="Uppercase (A-Z)",
    progress_color=ACCENT_COLOR
)

uppercase_switch.grid(row=0, column=0, padx=25, pady=12)
uppercase_switch.select()


lowercase_switch = ctk.CTkSwitch(
    options_frame,
    text="Lowercase (a-z)",
    progress_color=ACCENT_COLOR
)

lowercase_switch.grid(row=0, column=1, padx=25, pady=12)
lowercase_switch.select()


numbers_switch = ctk.CTkSwitch(
    options_frame,
    text="Numbers (0-9)",
    progress_color=ACCENT_COLOR
)

numbers_switch.grid(row=1, column=0, padx=25, pady=12)
numbers_switch.select()


symbols_switch = ctk.CTkSwitch(
    options_frame,
    text="Symbols (!@#$)",
    progress_color=ACCENT_COLOR
)

symbols_switch.grid(row=1, column=1, padx=25, pady=12)
symbols_switch.select()


# ---------------- STRENGTH CHECKER ----------------

def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(not c.isalnum() for c in password):
        score += 1

    if score <= 2:
        return "Weak", "#EF4444", score

    elif score <= 4:
        return "Medium", "#F59E0B", score

    else:
        return "Strong", "#22C55E", score


# ---------------- GENERATE PASSWORD ----------------

def generate_and_display():

    length = int(length_slider.get())

    uppercase = bool(uppercase_switch.get())
    lowercase = bool(lowercase_switch.get())
    numbers = bool(numbers_switch.get())
    symbols = bool(symbols_switch.get())

    try:

        password = generate_password(
            length,
            uppercase,
            lowercase,
            numbers,
            symbols
        )

        password_box.delete(0, "end")
        password_box.insert(0, password)

        strength, color, score = check_strength(password)

        strength_label.configure(
            text=f"Password Strength: {strength}",
            text_color=color
        )

        strength_bar.configure(
            progress_color=color
        )

        strength_bar.set(score / 6)

        status_label.configure(
            text="Password generated successfully!",
            text_color="#22C55E"
        )

    except ValueError as error:

        password_box.delete(0, "end")

        strength_label.configure(
            text="Password Strength: Not available"
        )

        strength_bar.set(0)

        status_label.configure(
            text=str(error),
            text_color="#EF4444"
        )


# ---------------- COPY PASSWORD ----------------

def copy_password():

    password = password_box.get()

    if password:

        try:
            pyperclip.copy(password)

            status_label.configure(
                text="Password copied successfully!",
                text_color="#22C55E"
            )

        except Exception:
            status_label.configure(
                text="Unable to copy password.",
                text_color="#EF4444"
            )

    else:

        status_label.configure(
            text="Generate a password first!",
            text_color="#EF4444"
        )


# ---------------- BUTTONS ----------------

buttons_frame = ctk.CTkFrame(
    card,
    fg_color="transparent"
)

buttons_frame.pack(pady=(22, 5))


generate_button = ctk.CTkButton(
    buttons_frame,
    text="Generate Password",
    width=210,
    height=45,
    corner_radius=12,
    fg_color=ACCENT_COLOR,
    hover_color="#7042D8",
    font=("Arial", 14, "bold"),
    command=generate_and_display
)

generate_button.grid(row=0, column=0, padx=10)


copy_button = ctk.CTkButton(
    buttons_frame,
    text="Copy Password",
    width=150,
    height=45,
    corner_radius=12,
    fg_color="#3B3B4D",
    hover_color="#505064",
    font=("Arial", 14),
    command=copy_password
)

copy_button.grid(row=0, column=1, padx=10)


# ---------------- STATUS MESSAGE ----------------

status_label = ctk.CTkLabel(
    card,
    text="Ready to generate your password",
    font=("Arial", 12),
    text_color="#A1A1AA"
)

status_label.pack(pady=15)

def toggle_password():

    global password_visible

    if password_visible:
        password_box.configure(show="*")
        visibility_button.configure(text="Show")
        password_visible = False

    else:
        password_box.configure(show="")
        visibility_button.configure(text="Hide")
        password_visible = True

visibility_button = ctk.CTkButton(
    card,
    text="Show",
    width=80,
    height=30,
    command=toggle_password
)

visibility_button.pack(pady=5)

# ---------------- RUN APPLICATION ----------------

app.mainloop()
