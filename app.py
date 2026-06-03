
import customtkinter as ctk
import pandas as pd
from PIL import Image
import webbrowser
import random
from tkcalendar import Calendar
from mood_detector import detect_mood
# ---------------- SETTINGS ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- LOAD CSV FILES ----------------
data = pd.read_csv("trips.csv")
weather_data = pd.read_csv("weather.csv")
planner_data = pd.read_csv("planner.csv")

# CLEAN COLUMN SPACES
data.columns = data.columns.str.strip()
weather_data.columns = weather_data.columns.str.strip()
planner_data.columns = planner_data.columns.str.strip()

selected_place = ""

# ---------------- WINDOW ----------------
app = ctk.CTk()
app.geometry("1400x820")
app.title("TripZen AI")

# ---------------- FUNCTIONS ----------------

# HOME
def show_home():

    result_label.configure(
        text="Welcome To TripZen AI\nDiscover Smart Destinations"
    )

# TRIPS
def show_trips():

    places = data["Place"].head(8).tolist()

    trips_text = "\n".join([f"✈ {place}" for place in places])

    result_label.configure(
        text=f"Popular Trips\n\n{trips_text}"
    )

# HOTELS
def show_hotels():

    hotel_text = (
        "🏨 Taj Resort - Goa\n"
        "💰 ₹5000 | ⭐ 4.8\n\n"

        "🏨 Beach Paradise - Goa\n"
        "💰 ₹3500 | ⭐ 4.5\n\n"

        "🏨 Snow View Hotel - Manali\n"
        "💰 ₹4000 | ⭐ 4.6"
    )

    result_label.configure(text=hotel_text)

# WEATHER
def show_weather():

    global selected_place

    if selected_place == "":

        result_label.configure(
            text="Generate A Smart Trip First"
        )

        return

    try:

        found = weather_data[
            weather_data["Place"].astype(str).str.strip().str.lower()
            ==
            selected_place.lower()
        ]

        if not found.empty:

            row = found.iloc[0]

            weather_text = (
                f"🌡 Temperature : {row['Temperature']}\n\n"
                f"☁ Climate : {row['Climate']}\n\n"
                f"💧 Humidity : {row['Humidity']}\n\n"
                f"🌧 Rain Chance : {row['Rain']}"
            )

            result_label.configure(text=weather_text)

        else:

            result_label.configure(
                text="No Weather Data Found"
            )

    except Exception as e:

        result_label.configure(
            text=f"Weather Error : {e}"
        )

# ---------------- PLANNER ----------------
def show_planner():

    global selected_place

    if selected_place == "":

        result_label.configure(
            text="Generate A Smart Trip First"
        )

        return

    try:

        plans = planner_data[
            planner_data["Place"].astype(str).str.strip().str.lower()
            ==
            selected_place.lower()
        ]

        if not plans.empty:

            planner_text = ""

            for index, row in plans.iterrows():

                planner_text += (
                    f"📅 {row['Day']}\n"
                    f"{row['Plan']}\n\n"
                )

            result_label.configure(text=planner_text)

        else:

            result_label.configure(
                text="No Planner Available"
            )

    except Exception as e:

        result_label.configure(
            text=f"Planner Error : {e}"
        )

# BUDGET
def show_budget():

    result_label.configure(
        text=
        "💰 Budget Planner\n\n"
        "Low : Under 10K\n\n"
        "Medium : 10K - 20K\n\n"
        "High : 20K+"
    )

# SETTINGS
def show_settings():

    result_label.configure(
        text="⚙️ Settings Panel\n\nDark Theme Enabled"
    )

def detect_user_mood():

    try:
        detected_mood = detect_mood()
        result_label.configure(
            text=f"😊 Detected Mood : {detected_mood}\n\nNow Click Generate Smart Trip"
        )

    except Exception as e:

        result_label.configure(
            text=f"Mood Detection Error : {e}"
        )

# ---------------- GENERATE SMART TRIP ----------------
def recommend_trip():

    global selected_place

    try:

        selected_mood = mood_box.get().strip()

        # CLEAN VALUES
        data["Mood"] = data["Mood"].astype(str).str.strip()
        data["Place"] = data["Place"].astype(str).str.strip()

        # FILTER DATA
        results = data[
            data["Mood"].str.lower()
            ==
            selected_mood.lower()
        ]

        if not results.empty:

            random_trip = results.sample(n=1).iloc[0]

            selected_place = random_trip["Place"]

            result_text = (
                f"✈ Destination : {random_trip['Place']}\n\n"
                f"💰 Budget : ₹{random_trip['Budget']}\n\n"
                f"🏔 Type : {random_trip['Type']}\n\n"
                f"🤖 AI Match : {random.randint(90,99)}%"
            )

            result_label.configure(text=result_text)

        else:

            result_label.configure(
                text="No Destinations Found"
            )

    except Exception as e:

        result_label.configure(
            text=f"Error : {e}"
        )
# ---------------- GOOGLE MAPS ----------------
def open_maps():

    global selected_place

    if selected_place != "":

        url = f"https://www.google.com/maps/search/{selected_place}"

        webbrowser.open(url)

    else:

        result_label.configure(
            text="Generate A Smart Trip First"
        )

# ---------------- BOOKING POPUP ----------------
def open_booking():

    global selected_place

    if selected_place == "":

        result_label.configure(
            text="Generate A Smart Trip First"
        )

        return

    booking_window = ctk.CTkToplevel(app)

    booking_window.geometry("420x500")

    booking_window.title("Trip Booking")

    booking_window.configure(fg_color="#111827")

    title = ctk.CTkLabel(
        booking_window,
        text="🗓 Book Your Trip",
        font=("Arial", 28, "bold"),
        text_color="white"
    )
    title.pack(pady=20)

    place_label = ctk.CTkLabel(
        booking_window,
        text=f"📍 {selected_place}",
        font=("Arial", 20, "bold"),
        text_color="#38bdf8"
    )
    place_label.pack(pady=10)

    cal = Calendar(
        booking_window,
        selectmode="day",
        year=2026,
        month=5,
        day=28
    )

    cal.pack(pady=15)

    def confirm_booking():

        selected_date = cal.get_date()

        result_label.configure(
            text=
            f"✅ Trip Booked Successfully\n\n"
            f"📍 {selected_place}\n"
            f"📅 {selected_date}"
        )

        booking_window.destroy()

    confirm_btn = ctk.CTkButton(
        booking_window,
        text="Confirm Booking",
        command=confirm_booking,
        width=240,
        height=48,
        corner_radius=15,
        fg_color="#22c55e",
        hover_color="#16a34a",
        font=("Arial", 17, "bold")
    )
    confirm_btn.pack(pady=18)

    close_btn = ctk.CTkButton(
        booking_window,
        text="Close",
        command=booking_window.destroy,
        width=240,
        height=45,
        corner_radius=15,
        fg_color="#ef4444",
        hover_color="#dc2626",
        font=("Arial", 16, "bold")
    )
    close_btn.pack()

# ---------------- SIDEBAR ----------------
sidebar = ctk.CTkFrame(
    app,
    width=240,
    fg_color="#0f172a"
)
sidebar.pack(side="left", fill="y")

# LOGO
logo = ctk.CTkLabel(
    sidebar,
    text="✈ TripZen AI",
    font=("Arial", 34, "bold"),
    text_color="white"
)
logo.pack(pady=35)

# BUTTON STYLE
btn_style = {
    "height": 52,
    "corner_radius": 18,
    "fg_color": "#2563eb",
    "hover_color": "#3b82f6",
    "font": ("Arial", 18, "bold")
}

# MENU BUTTONS
ctk.CTkButton(sidebar, text="🏠 Home", command=show_home, **btn_style).pack(pady=10, padx=20)
ctk.CTkButton(sidebar, text="🧳 Trips", command=show_trips, **btn_style).pack(pady=10, padx=20)
ctk.CTkButton(sidebar, text="🏨 Hotels", command=show_hotels, **btn_style).pack(pady=10, padx=20)
ctk.CTkButton(sidebar, text="🌦 Weather", command=show_weather, **btn_style).pack(pady=10, padx=20)
ctk.CTkButton(sidebar, text="📅 Planner", command=show_planner, **btn_style).pack(pady=10, padx=20)
ctk.CTkButton(sidebar, text="💰 Budget", command=show_budget, **btn_style).pack(pady=10, padx=20)
ctk.CTkButton(sidebar, text="⚙ Settings", command=show_settings, **btn_style).pack(pady=10, padx=20)
ctk.CTkButton(sidebar, text="📷 Detect Mood", command=detect_user_mood, **btn_style).pack(pady=10, padx=20)
# ---------------- MAIN AREA ----------------
main = ctk.CTkFrame(
    app,
    fg_color="#000000"
)
main.pack(side="right", fill="both", expand=True)

# ---------------- BACKGROUND IMAGE ----------------
bg_image = ctk.CTkImage(
    light_image=Image.open("assets/travel_bg.jpg"),
    dark_image=Image.open("assets/travel_bg.jpg"),
    size=(1400, 900)
)

bg_label = ctk.CTkLabel(
    main,
    image=bg_image,
    text=""
)

bg_label.place(relwidth=1, relheight=1)

# ---------------- TITLE ----------------
title = ctk.CTkLabel(
    main,
    text="🌍 Mood Based Smart Travel Planner",
    font=("Arial", 28, "bold"),
    text_color="white",
    fg_color="#111111",
    corner_radius=12,
    padx=15,
    pady=6
)
title.pack(pady=(18, 4))

# ---------------- SUBTITLE ----------------
subtitle = ctk.CTkLabel(
    main,
    text="AI Powered Personalized Trip Recommendations",
    font=("Arial", 13),
    text_color="#dbeafe",
    fg_color="#111111",
    corner_radius=8,
    padx=10,
    pady=3
)
subtitle.pack()

# ---------------- INFO BAR ----------------
info_frame = ctk.CTkFrame(
    main,
    width=700,
    height=42,
    corner_radius=14,
    fg_color="#111111"
)
info_frame.pack(pady=18)

info_label = ctk.CTkLabel(
    info_frame,
    text="🌎 Explore India • Hidden Destinations • Smart AI Routes",
    font=("Arial", 15, "bold"),
    text_color="#38bdf8"
)
info_label.place(relx=0.5, rely=0.5, anchor="center")

# ---------------- MOOD LABEL ----------------
mood_label = ctk.CTkLabel(
    main,
    text="Select Your Mood",
    font=("Arial", 22, "bold"),
    text_color="white",
    fg_color="#111111",
    corner_radius=10,
    padx=12,
    pady=5
)
mood_label.pack(pady=(10, 8))

# ---------------- MOOD COMBOBOX ----------------
moods = data["Mood"].dropna().unique().tolist()

mood_box = ctk.CTkComboBox(
    main,
    values=moods,
    width=360,
    height=48,
    font=("Arial", 18),
    corner_radius=14,
    border_width=2,
    fg_color="#111827",
    button_color="#0ea5e9",
    button_hover_color="#0284c7"
)

mood_box.pack(pady=8)

# DEFAULT VALUE
if moods:
    mood_box.set(moods[0])

# ---------------- RESULT CARD ----------------
result_card = ctk.CTkFrame(
    main,
    width=430,
    height=220,
    corner_radius=25,
    fg_color="#0f172a",
    border_width=2,
    border_color="#38bdf8"
)
result_card.pack(pady=18)

# RESULT TITLE
result_title = ctk.CTkLabel(
    result_card,
    text="✈ AI Recommendations",
    font=("Arial", 22, "bold"),
    text_color="white"
)
result_title.pack(pady=(16, 8))

# RESULT LABEL
result_label = ctk.CTkLabel(
    result_card,
    text="Welcome To TripZen AI\nDiscover Smart Destinations",
    font=("Arial", 16),
    justify="center",
    text_color="#e2e8f0"
)
result_label.pack(expand=True)

# ---------------- BUTTON FRAME ----------------
button_frame = ctk.CTkFrame(
    main,
    fg_color="transparent"
)
button_frame.pack(pady=10)

# GENERATE BUTTON
recommend_btn = ctk.CTkButton(
    button_frame,
    text="Generate Smart Trip",
    command=recommend_trip,
    width=320,
    height=50,
    font=("Arial", 18, "bold"),
    corner_radius=18,
    fg_color="#22d3ee",
    hover_color="#06b6d4",
    text_color="black"
)
recommend_btn.pack(pady=8)

# MAPS BUTTON
maps_btn = ctk.CTkButton(
    button_frame,
    text="🗺 Open In Google Maps",
    command=open_maps,
    width=320,
    height=46,
    font=("Arial", 16, "bold"),
    corner_radius=18,
    fg_color="#10b981",
    hover_color="#059669",
    text_color="white"
)
maps_btn.pack(pady=8)

# BOOK BUTTON
book_btn = ctk.CTkButton(
    button_frame,
    text="🗓 Book Trip",
    command=open_booking,
    width=320,
    height=46,
    font=("Arial", 16, "bold"),
    corner_radius=18,
    fg_color="#facc15",
    hover_color="#eab308",
    text_color="black"
)
book_btn.pack(pady=8)

# ---------------- RUN APP ----------------
app.mainloop()