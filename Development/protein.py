import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("RoyTheme.json")

app = ctk.CTk()
app.resizable(False, False)
app.geometry("650x750")
app.title("Rescue My Diet")

food_group = "Protein"
subheading_one_string = "- Builds and repairs tissues: Especially important for muscles, skin, and \norgans.\n- Supports the immune system: Helps make antibodies to fight \ninfections.\n- Produces enzymes and hormones: Essential for digestion and \nregulating body functions.\n- Provides energy: Though not the body's main energy source, protein\ncan be used for fuel when necessary."
vegan_string = ""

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

lentils = ctk.CTkLabel(frame, text=f"•  Lentils: 18g of protein per 1 cup (cooked)", fg_color="transparent", justify="left", text_color="green")
lentils.place(y=300, anchor="nw", x=15)
tofu = ctk.CTkLabel(frame, text=f"•  Tofu: 10g of protein per ½ cup", fg_color="transparent", justify="left", text_color="green")
tofu.place(y=320, anchor="nw", x=15)

yogurt = ctk.CTkLabel(frame, text=f"•  Greek yogurt: 10g of protein per 100g", fg_color="transparent", justify="left", text_color="yellow")
yogurt.place(y=380, anchor="nw", x=15)
egg = ctk.CTkLabel(frame, text=f"•  Eggs: 6g of protein per large egg", fg_color="transparent", justify="left", text_color="yellow")
egg.place(y=400, anchor="nw", x=15)

salmon = ctk.CTkLabel(frame, text=f"•  Salmon: 22g of protein per 3 ounces (85g)", fg_color="transparent", justify="left", text_color="yellow")
salmon.place(y=460, anchor="nw", x=15)
cod = ctk.CTkLabel(frame, text=f"•  Cod: 20g of protein per 3 ounces (85g)", fg_color="transparent", justify="left", text_color="green")
cod.place(y=480, anchor="nw", x=15)

chicken = ctk.CTkLabel(frame, text=f"•  Chicken breast: 26g of protein per 3 ounces (85g)", fg_color="transparent", justify="left", text_color="yellow")
chicken.place(y=540, anchor="nw", x=15)
beef = ctk.CTkLabel(frame, text=f"•  Beef: 22g of protein per 3 ounces (85g)", fg_color="transparent", justify="left", text_color="red")
beef.place(y=560, anchor="nw", x=15)

link1 = ctk.CTkLabel(frame, text=f"https://www.verywellhealth.com/what-is-a-protein-5076292", fg_color="transparent", justify="left", text_color="blue")
link1.place(y=630, anchor="nw", x=15)

link2 = ctk.CTkLabel(frame, text=f"https://www.youtube.com/watch?v=HSCUAjZQhXI", fg_color="transparent", justify="left", text_color="blue")
link2.place(y=650, anchor="nw", x=15)

link3 = ctk.CTkLabel(frame, text=f"https://www.healthline.com/nutrition/high-protein-foods", fg_color="transparent", justify="left", text_color="blue")
link3.place(y=670, anchor="nw", x=15)

aiframe = ctk.CTkFrame(app, width=200, border_width=1, fg_color="#0f0f0f")
aiframe.place(anchor="e", relx=1, rely=0.5, relheight=1)

app.mainloop()