import customtkinter as ctk
from openai import OpenAI
from tkinter import PhotoImage

# Variables #

currentTopic = "Diets"

# OpenAI
client = OpenAI(api_key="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")

def ask_AI(Msg, Personality):
    if Personality != "":
        personality = Personality
    else:
        personality = "Give advice on how I should stop having too much " + currentTopic
        
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": personality},
            {
                "role": "user",
                "content": Msg
            }
        ]
    )
    return completion.choices[0].message.content

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("RoyTheme.json")

app = ctk.CTk()
app.title("Rescue My Diet!")

app.resizable(False, False)

# Font sizes #

largeFont = ctk.CTkFont("Montserrat", size=15)
mediumFont = ctk.CTkFont("Montserrat", size=13)
chatFont = ctk.CTkFont("Fira Code", size=10)

largefont = ctk.CTkFont("Montserrat", size=25, weight="normal")
mediumfont = ctk.CTkFont("Montserrat", size=17, weight="normal", underline=True)
smallfont = ctk.CTkFont("Montserrat", size=14, weight="normal")

def add_ai():
    global aiFrame

    def send():
        chatInput = aiChatInput.get()
        if chatInput != "":
            aiChatInput.delete(0, ctk.END)
            aiChatInput.configure(state="disabled")
            aiChat.insert(ctk.END, "YOU: " + chatInput + "\nGPT: " + ask_AI(chatInput, "") + "\n")
            aiChatInput.configure(state="normal")

    aiFrame = ctk.CTkFrame(master=app, width=195, height=740, fg_color="#0a0a0a", border_width=1)
    aiFrame.place(anchor="e", x=645, rely=0.5)
    aiChatLabel = ctk.CTkLabel(master=aiFrame, text="Ask AI: " + currentTopic, font=largeFont)
    aiChatLabel.place(anchor="n", y=1, relx=0.5, relheight=0.03)
    aiChatModel = ctk.CTkLabel(master=aiFrame, text="gpt-4o-mini", font=chatFont, text_color="#505050")
    aiChatModel.place(anchor="n", relx=0.5, rely=0.03, relheight=0.02)
    aiChat = ctk.CTkTextbox(master=aiFrame, font=chatFont, state="normal")
    aiChat.place(anchor="n", relx=0.5, rely=0.06, relwidth=0.9, relheight=0.85)
    aiChatInput = ctk.CTkEntry(master=aiFrame, placeholder_text="Input")
    aiChatInput.place(anchor="n", relx=0.5, rely=0.92, relwidth=0.9, relheight=0.03)
    aiChatSend = ctk.CTkButton(master=aiFrame, text="Send", fg_color="#000000", command=send)
    aiChatSend.place(anchor="s", relx=0.5, rely=0.99, relwidth=0.5, relheight=0.03)

def proteins_page():
    global currentTopic
    currentTopic = "Proteins"
    destroy_main_page()
    add_ai()
    app.geometry("650x750")

    food_group = "Protein"
    subheading_one_string = "- Builds and repairs tissues: Especially important for muscles, skin, and \norgans.\n- Supports the immune system: Helps make antibodies to fight \ninfections.\n- Produces enzymes and hormones: Essential for digestion and \nregulating body functions.\n- Provides energy: Though not the body's main energy source, protein\ncan be used for fuel when necessary."
    vegan_string = ""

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

def carbs_page():
    global currentTopic
    currentTopic = "Carbs"
    destroy_main_page()
    add_ai()
    app.geometry("650x750")

    food_group = "Carbohydrate"
    subheading_one_string = "- Main energy source: Carbohydrates are the body's primary fuel, \nespecially for the brain and muscles.\n- Supports digestion: Certain carbs like fiber help with digestion and \nprevent constipation.\n- Stores energy: Carbohydrates are stored as glycogen in muscles and \nthe liver for later use.\n- Regulates blood sugar: Complex carbs help maintain stable blood \nsugar levels by releasing energy gradually."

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

def fats_page():
    global currentTopic
    currentTopic = "Fats"
    destroy_main_page()
    add_ai()
    app.geometry("650x750")

def nutrients_page():
    global currentTopic
    currentTopic = "Nutrients"
    destroy_main_page()
    add_ai()
    app.geometry("650x750")

def fibres_page():
    global currentTopic
    currentTopic = "Fibres"
    destroy_main_page()
    add_ai()
    app.geometry("650x750")

def water_page():
    global currentTopic
    currentTopic = "Water"
    destroy_main_page()
    add_ai()
    app.geometry("650x750")

def destroy_main_page():

    instructions.destroy()
    dietEntry.destroy()
    enterButton.destroy()
    label.destroy()
    buttonsFrame.destroy()
    proteinsButton.destroy()
    carbsButton.destroy()
    fatsButton.destroy()
    nutrientsButton.destroy()
    fibresButton.destroy()
    waterButton.destroy()

def main_page():
    app.geometry("450x200")
    # global stuff
    global instructions
    global dietEntry
    global enterButton
    global label
    global buttonsFrame
    global proteinsButton
    global carbsButton
    global fatsButton
    global nutrientsButton
    global fibresButton
    global waterButton

    # Button Functions #
    def pick_page():
        if dietEntry.get() != "":
            relatedPage = ask_AI("My diet: " + dietEntry.get(), "Say just one word of which one I should have more of for variation?: Proteins, Carbs, Fats, Nutrients, Fibres, Water. Don't use full stop. If can't, pick random.")
            print(relatedPage)
            if relatedPage == "Proteins":
                proteins_page()
            elif relatedPage == "Carbs":
                carbs_page()
            elif relatedPage == "Fats":
                fats_page()
            elif relatedPage == "Nutrients":
                nutrients_page()
            elif relatedPage == "Fibres":
                fibres_page()
            elif relatedPage == "Water":
                water_page()

    instructions = ctk.CTkLabel(master=app, text="Describe your diet so we can help you:", font=mediumFont)
    instructions.place(relwidth=1, relheight=0.1)

    dietEntry = ctk.CTkEntry(master=app, placeholder_text="Write here")
    dietEntry.place(anchor="n", relx=0.5, rely=0.12, relwidth=0.85, relheight = 0.15)

    enterButton = ctk.CTkButton(master=app, text="Enter", command=pick_page)
    enterButton.place(anchor="n", relx=0.5, rely=0.3, relwidth=0.3, relheight=0.13)

    label = ctk.CTkLabel(master=app, text="Or choose one of the following your diet lacks in:", font=mediumFont)
    label.place(rely=0.45, relwidth=1, relheight=0.1)

    buttonsFrame = ctk.CTkFrame(master=app)
    buttonsFrame.place(anchor="n", relx=0.5, rely=0.57, relwidth=0.85, relheight=0.35)

    #0.3x3=0.9 so 0.1 for padding. add 0.03 for padding.

    proteinsButton = ctk.CTkButton(master=buttonsFrame, text="Proteins", fg_color="#8a4237", hover_color="#5c2c25", border_color="#87554d", command=proteins_page)
    proteinsButton.place(relwidth=0.32, relheight=0.45)

    carbsButton = ctk.CTkButton(master=buttonsFrame, text="Carbohydrates", fg_color="#8a5b37", hover_color="#5c3d25", border_color="#87694d", command=carbs_page)
    carbsButton.place(anchor="n", relx=0.5, relwidth=0.32, relheight=0.45)

    fatsButton = ctk.CTkButton(master=buttonsFrame, text="Fats", fg_color="#8c355b", hover_color="#592343", border_color="#854c6b", state="normal", command=fats_page)
    fatsButton.place(anchor="ne", relx=1, relwidth=0.32, relheight=0.45)

    # Second row #
    nutrientsButton = ctk.CTkButton(master=buttonsFrame, text="Nutrients", fg_color="#4a8a37", hover_color="#315c25", border_color="#5d874d", state="normal", command=nutrients_page)
    nutrientsButton.place(rely=0.55, relwidth=0.32, relheight=0.45)

    fibresButton = ctk.CTkButton(master=buttonsFrame, text="Fibres", fg_color="#8a8a37", hover_color="#5b5c25", border_color="#87874d", state="normal", command=fibres_page)
    fibresButton.place(anchor="n", relx=0.5, rely=0.55, relwidth=0.32, relheight=0.45)

    waterButton = ctk.CTkButton(master=buttonsFrame, text="Water", fg_color="#374c8a", hover_color="#253e5c", border_color="#4d5e87", state="normal", command=water_page)
    waterButton.place(anchor="ne", relx=1, rely=0.55, relwidth=0.32, relheight=0.45)


main_page()

app.mainloop()