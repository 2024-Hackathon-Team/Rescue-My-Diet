import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("RoyTheme.json")

app = ctk.CTk()
app.resizable(False, False)
app.geometry("650x750")
app.title("Rescue My Diet")

food_group = "Carbohydrate"
subheading_one_string = "- Main energy source: Carbohydrates are the body's primary fuel, \nespecially for the brain and muscles.\n- Supports digestion: Certain carbs like fiber help with digestion and \nprevent constipation.\n- Stores energy: Carbohydrates are stored as glycogen in muscles and \nthe liver for later use.\n- Regulates blood sugar: Complex carbs help maintain stable blood \nsugar levels by releasing energy gradually."

largefont = ctk.CTkFont("Montserrat", size=25, weight="normal")
mediumfont = ctk.CTkFont("Montserrat", size=17, weight="normal", underline=True)
smallfont = ctk.CTkFont("Montserrat", size=14, weight="normal")

frame = ctk.CTkFrame(app, width=450)
frame.place(relheight=1)

heading = ctk.CTkLabel(frame, text=food_group, fg_color="transparent", font=largefont)
heading.place(relwidth="1")

subheading_one = ctk.CTkLabel(frame, text="What is it for?", fg_color="transparent", font=mediumfont)
subheading_one.place(y=45, relwidth=1)

subheading_one_text = ctk.CTkLabel(frame, text=subheading_one_string, justify="left", fg_color="transparent")
subheading_one_text.place(x=15, y=80)

subheading_two = ctk.CTkLabel(frame, text=f"Sources of {food_group}?", fg_color="transparent", font=mediumfont)
subheading_two.place(y=240, anchor="nw", relwidth=1)

subheading_three = ctk.CTkLabel(frame, text=f"Useful links:", fg_color="transparent", font=mediumfont)
subheading_three.place(y=600, anchor="nw", relwidth=1)

vegan_label = ctk.CTkLabel(frame, text=f"Vegan:", fg_color="transparent", font=smallfont)
vegan_label.place(y=270, anchor="nw", x=15)

vegetarian_label = ctk.CTkLabel(frame, text=f"Vegetarian (includes dairy and eggs):", fg_color="transparent", font=smallfont)
vegetarian_label.place(y=350, anchor="nw", x=15)

pescatarian_label = ctk.CTkLabel(frame, text=f"Pescatarian (includes fish):", fg_color="transparent", font=smallfont)
pescatarian_label.place(y=430, anchor="nw", x=15)

omnivore_label = ctk.CTkLabel(frame, text=f"Omnivore (includes all animal products):", fg_color="transparent", font=smallfont)
omnivore_label.place(y=510, anchor="nw", x=15)
#food labels (individual)

a = ctk.CTkLabel(frame, text=f"•  Quinoa: 39g of carbs per 1 cup (cooked)", fg_color="transparent", justify="left", text_color="green")
a.place(y=300, anchor="nw", x=15)
b = ctk.CTkLabel(frame, text=f"•  Sweet potatoes: 27g of carbs per 1 medium sweet potato", fg_color="transparent", justify="left", text_color="green")
b.place(y=320, anchor="nw", x=15)

c = ctk.CTkLabel(frame, text=f"•  Oats: 27g of carbs per ½ cup (dry)", fg_color="transparent", justify="left", text_color="green")
c.place(y=380, anchor="nw", x=15)
d = ctk.CTkLabel(frame, text=f"•  Bananas: 27g of carbs per 1 medium banana", fg_color="transparent", justify="left", text_color="green")
d.place(y=400, anchor="nw", x=15)

e = ctk.CTkLabel(frame, text=f"•  Brown rice: 45g of carbs per 1 cup (cooked)", fg_color="transparent", justify="left", text_color="green")
e.place(y=460, anchor="nw", x=15)
f = ctk.CTkLabel(frame, text=f"•  Whole grain bread: 12g of carbs per slice", fg_color="transparent", justify="left", text_color="yellow")
f.place(y=480, anchor="nw", x=15)

g = ctk.CTkLabel(frame, text=f"•  White bread: 14g of carbs per slice)", fg_color="transparent", justify="left", text_color="red")
g.place(y=540, anchor="nw", x=15)
h = ctk.CTkLabel(frame, text=f"•  Pasta: 43g of carbs per 1 cup (cooked)", fg_color="transparent", justify="left", text_color="yellow")
h.place(y=560, anchor="nw", x=15)

link1 = ctk.CTkLabel(frame, text=f"https://my.clevelandclinic.org/health/articles/15416-carbohydrates", fg_color="transparent", justify="left", text_color="blue")
link1.place(y=630, anchor="nw", x=15)

link2 = ctk.CTkLabel(frame, text=f"https://www.healthline.com/nutrition/good-carbs-bad-carbs", fg_color="transparent", justify="left", text_color="blue")
link2.place(y=650, anchor="nw", x=15)

link3 = ctk.CTkLabel(frame, text=f"https://www.youtube.com/watch?v=jQi84TnstI4", fg_color="transparent", justify="left", text_color="blue")
link3.place(y=670, anchor="nw", x=15)

aiframe = ctk.CTkFrame(app, width=200, border_width=1, fg_color="#0f0f0f")
aiframe.place(anchor="e", relx=1, rely=0.5, relheight=1)

app.mainloop()