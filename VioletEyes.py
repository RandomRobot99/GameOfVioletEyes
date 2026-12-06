import random

PURPLE = "\033[95m"
END = "\033[0m"


def purple(text):
    return f"{PURPLE}{text}{END}"


gameloop = False


def roll():
    return random.randint(1, 6)


def roll2():
    return random.randint(7, 14)


WLKG = roll2()


def WatcherNameMaker():
    characters = [
        "a",
        "A",
        "b",
        "B",
        "c",
        "d",
        "D",
        "e",
        "E",
        "f",
        "F",
        "g",
        "G",
        "h",
        "H",
        "i",
        "I",
        "j",
        "J",
        "k",
        "K",
        "l",
        "L",
        "m",
        "M",
        "n",
        "N",
        "o",
        "O",
        "p",
        "P",
        "q",
        "Q",
        "r",
        "R",
        "s",
        "S",
        "t",
        "T",
        "u",
        "U",
        "v",
        "V",
        "w",
        "W",
        "x",
        "X",
        "y",
        "Y",
        "z",
        "Z",
        "~",
        "-",
    ]
    Amount = roll()
    WatcherName = "".join(random.sample(characters, Amount))
    return WatcherName


def random_error():
    code = roll()
    if code == 1:
        print("Error Code: ", code)
        print("Reason: Trying to Be Cheeky")
    elif code == 2:
        print("Error Code: ", code)
        print("Reason: Why are you seeing this?")
    elif code == 3:
        print("Error Code: ", code)
        print(purple("ᒷ∷∷𝙹∷"))
    elif code == 4:
        print("Error Code: ", code)
        print("I couldn't think of what to put here")
    else:
        print("Error Code: ", code)
        print(
            "Go read my fics on SpaceBattles, under RandomRobot99 or check out my art on UnVale under the same name."
        )


def Cast_Selector():
    global WLKG
    castMember = {
        "strength": "",
        "speed": "",
        "mana": "",
        "species": "",
        "name": "",
        "class": "",
        "intelligence": "",
        "stat_points": 10,
        "inventory": [],
        "WatcherName": WatcherNameMaker(),
        "health": "",
        "level": "1",
    }
    castMember["name"] = input("What is your first name? ")
    castMember["last_name"] = input("What is your last name? ")
    roll_result = roll()

    while castMember["species"] == "":
        if roll_result <= 5:
            print("What's your species?")
            print("1. Human")
            print("2. Elf")
            print("3. Orc")
            print("4. Goblin")
            print("5. Golem")
            print("6. Hybrid")
            SPECIES = input("Select a number from 1-6: ")
        elif roll_result == 6:
            print("What's your species?")
            print(purple("0. ∴ᔑℸ ̣ᓵ⍑ᒷ∷"))
            print("1. Human")
            print("2. Elf")
            print("3. Orc")
            print("4. Goblin")
            print("5. Golem")
            print("6. Hybrid")
            SPECIES = input("Select a number from 0-6: ")

        if SPECIES == "0" and roll_result == 6:
            castMember["speed"] = 20
            castMember["strength"] = 25
            castMember["health"] = 25
            castMember["species"] = "Pureborn Watcher"
            castMember["mana"] = 30
            castMember["intelligence"] = 30
            castMember["inventory"].extend(["Ornate Mask", "Ornate Robes"])
        elif SPECIES == "1":
            castMember["strength"] = 5
            castMember["speed"] = 5
            castMember["mana"] = 25
            castMember["species"] = "Human"
            castMember["intelligence"] = 10
            castMember["health"] = 10
        elif SPECIES == "2":
            castMember["strength"] = 3
            castMember["speed"] = 6
            castMember["mana"] = 40
            castMember["species"] = "Elf"
            castMember["intelligence"] = 12
        elif SPECIES == "3":
            castMember["strength"] = 8
            castMember["speed"] = 3
            castMember["mana"] = 15
            castMember["species"] = "Orc"
            castMember["intelligence"] = 5
            castMember["health"] = 15
        elif SPECIES == "4":
            castMember["strength"] = 4
            castMember["speed"] = 7
            castMember["mana"] = 30
            castMember["species"] = "Goblin"
            castMember["intelligence"] = 8
            castMember["health"] = 5
        elif SPECIES == "5":
            castMember["strength"] = 10
            castMember["speed"] = 2
            castMember["mana"] = 10
            castMember["species"] = "Golem"
            castMember["intelligence"] = 3
            castMember["health"] = 20
        elif SPECIES == "6":
            while castMember["species"] == "":
                print("Which animal:")
                print("1. Avian")
                print("2. Slime")
                print("3. Vex")
                print("4. Deer")
                print("5. Demon")
                print("6. Elemental")
                AnimalChoice = input("Select an option 1-6: ")
                if AnimalChoice == "6":
                    while castMember["species"] == "":
                        print("Which type?")
                        print("1. Water")
                        print("2. Fire")
                        print("3. Earth")
                        print("4. Air")
                        print("5. Lightning")
                        print("6. Metal")
                        ElementalChoice = input("Select an option 1-6: ")
                        if ElementalChoice == "1":
                            castMember["strength"] = 10
                            castMember["speed"] = 15
                            castMember["mana"] = 25
                            castMember["intelligence"] = 10
                            castMember["health"] = 18
                            castMember["species"] = "Water Elemental Hybrid"
                        elif ElementalChoice == "2":
                            castMember["strength"] = 15
                            castMember["speed"] = 10
                            castMember["mana"] = 25
                            castMember["intelligence"] = 8
                            castMember["health"] = 18
                            castMember["species"] = "Fire Elemental Hybrid"
                        elif ElementalChoice == "3":
                            castMember["strength"] = 15
                            castMember["speed"] = 8
                            castMember["mana"] = 25
                            castMember["intelligence"] = 18
                            castMember["health"] = 17
                            castMember["species"] = "Earth Elemental Hybrid"
                        elif ElementalChoice == "4":
                            castMember["strength"] = 8
                            castMember["speed"] = 15
                            castMember["mana"] = 25
                            castMember["intelligence"] = 18
                            castMember["health"] = 20
                            castMember["species"] = "Air Elemental Hybrid"
                        elif ElementalChoice == "5":
                            castMember["strength"] = 15
                            castMember["speed"] = 18
                            castMember["mana"] = 25
                            castMember["intelligence"] = 15
                            castMember["health"] = 20
                            castMember["species"] = "Lightning Elemental Hybrid"
                        elif ElementalChoice == "6":
                            castMember["strength"] = 20
                            castMember["speed"] = 5
                            castMember["mana"] = 25
                            castMember["intelligence"] = 15
                            castMember["health"] = 25
                            castMember["species"] = "Metal Elemental Hybrid"
                        else:
                            random_error()
                elif AnimalChoice == "1":
                    castMember["species"] = "Avian Hybrid"
                    castMember["speed"] = 15
                    castMember["strength"] = 5
                    castMember["intelligence"] = 10
                    castMember["mana"] = 20
                    castMember["health"] = 10
                elif AnimalChoice == "2":
                    castMember["species"] = "Slime Hybrid"
                    castMember["speed"] = 2
                    castMember["strength"] = 10
                    castMember["intelligence"] = 5
                    castMember["mana"] = 30
                    castMember["health"] = 15
                elif AnimalChoice == "3":
                    castMember["species"] = "Vex Hybrid"
                    castMember["speed"] = 8
                    castMember["strength"] = 7
                    castMember["intelligence"] = 8
                    castMember["mana"] = 25
                    castMember["health"] = 12
                elif AnimalChoice == "4":
                    castMember["species"] = "Deer Hybrid"
                    castMember["speed"] = 12
                    castMember["strength"] = 6
                    castMember["intelligence"] = 7
                    castMember["mana"] = 15
                    castMember["health"] = 8
                elif AnimalChoice == "5":
                    castMember["species"] = "Demon Hybrid"
                    castMember["speed"] = 10
                    castMember["strength"] = 8
                    castMember["intelligence"] = 10
                    castMember["mana"] = 25
                    castMember["health"] = 15
                else:
                    random_error()
        else:
            random_error()

    if SPECIES == "0" and roll_result == 6:
        castMember["strength"] = 10
        castMember["speed"] = 10
        castMember["mana"] = 100
        castMember["species"] = "Pureborn Watcher"
        castMember["intelligence"] = 100

    if roll_result <= 5:
        print("1. Mage")
        print("2. Warrior")
        print("3. Rogue")
        print("4. Artificer")
        print("5. Alchemist")
        classChoice = input("Select a number 1-5: ")
    elif roll_result == 6:
        print("1. Mage")
        print("2. Warrior")
        print("3. Rogue")
        print("4. Artificer")
        print("5. Alchemist")
        print(purple("6. Watcher Acolyte"))
        classChoice = input("Select a number 1-6: ")

    if classChoice == "1":
        castMember["mana"] += 15
        castMember["intelligence"] += 10
        castMember["class"] = "Mage"
        castMember["inventory"].extend(["Staff", "Old Robes"])
    elif classChoice == "2":
        castMember["speed"] += 5
        castMember["strength"] += 5
        castMember["class"] = "Warrior"
        castMember["inventory"].extend(["Old Sword", "Iron Armor"])
    elif classChoice == "3":
        castMember["speed"] += 10
        castMember["intelligence"] += 5
        castMember["class"] = "Rogue"
        castMember["inventory"].extend(
            ["Basic Daggers", "Tattered Cloak", "Basic Shortbow"]
        )
    elif classChoice == "4":
        castMember["intelligence"] += 15
        castMember["mana"] += 5
        castMember["class"] = "Artificer"
        castMember["inventory"].extend(["Basic Magic Handcannon", "Rune Carving Kit"])
    elif classChoice == "5":
        castMember["class"] = "Alchemist"
        castMember["intelligence"] += 10
        castMember["inventory"].extend(
            ["Basic Healing Tonic", "Basic Damage Potion", "Alchemy Kit"]
        )
    elif classChoice == "6" and roll_result == 6:
        castMember["mana"] += 20
        castMember["intelligence"] += 20
        castMember["class"] = "Watcher Acolyte"
        castMember["inventory"].extend(["Basic Mask", "Robes Of The All Seeing Eye"])
    else:
        print("Invalid class choice, defaulting to Mage.")
        castMember["mana"] += 15
        castMember["intelligence"] += 10
        castMember["class"] = "Mage"
        castMember["inventory"].extend(["Staff", "Old Robes"])

    print("You have chosen your role.")
    print("Name:", castMember["name"], castMember["last_name"])
    if castMember["species"] == "Pureborn Watcher":
        print("Species:", purple(castMember["species"]))
    else:
        print("Species:", castMember["species"])
    print("Class:", castMember["class"])
    print("Strength:", castMember["strength"])
    print("Speed:", castMember["speed"])
    print("Mana:", castMember["mana"])
    print("Intelligence:", castMember["intelligence"])
    print("Inventory:", ", ".join(castMember["inventory"]))
    if castMember["species"] == "Pureborn Watcher":
        print(purple("True Name: " + castMember["WatcherName"]))
    return castMember


castMember = Cast_Selector()
begin = input("Type Begin to continue ")


def GAMESTART():
    global begin
    if begin.lower() == "begin":
        print("The game of Violet Eyes and many lives has begun.")
        print("You come to in a small alcove.")
        Voices1 = roll()
        if Voices1 == 6:
            print(
                "You hear a faint whispered conversation by the entrance. Craning your head to look you see nothing."
            )
            return
        if Voices1 <= 5:
            print(
                "You see a faint outline of a figure before they vanish in a burst of purple light."
            )
            return
    else:
        print("You linger in the darkness, unsure how to begin...")


GAMESTART()
print("Picking yourself off the ground you take a glance at your surroundings.")
print("On the nearby wall you see a poster nearby.")


def POSTER():
    print(
        "You see a poster of a",
        castMember["species"].lower(),
        "who looks similar to you.",
    )
    print("It reads: Person Missing. Please report any sighting to the police.")


POSTER()


def SHAKEHEAD():
    print("Shaking your head to clear your thoughts.")
    INTRUSIVETHOUGHTS = roll()
    if INTRUSIVETHOUGHTS == 6:
        print("You hear something.")
        print(purple("ᓭᒷᒷ ℸ ̣⍑ᒷ ⎓ꖎᒷ⟍̅˧ᒷꖎ¦リ˧ ¦ᓭ ∷ᒷℸ ̣⚍∷リ¦リ˧ ℸ ̣𝙹 ⚍ᓭ リ𝙹 ⍑ᒷ ¦ᓭリℸ ̣."))
        return
    if INTRUSIVETHOUGHTS <= 5 or castMember["species"] == "Pureborn Watcher":
        print("You feel like someone's watching you.")
        return


SHAKEHEAD()
print(
    "Glancing up at a bar, you see an human staring at you with obvious fear in their eyes."
)
print(
    '"Get out of my bar you purple devil!" The presumed owner of the bar shouts at you, brandishing a sword.'
)


def response():
    print("What do you say?")
    print("1. I don't mean any harm.")
    print("2. What do you mean?")
    print("3. Fine then.")
    response = input("Select a number 1-3: ")
    if response == "1":
        print("The bartender gestures with his sword for you to go on.")
        print("1A. I just woke up.")
        print("1B. I came in, looking for shelter from the cold.")
        response1 = input("Select A or B: ").lower()
        if response1 == "a":
            print(
                '"So what you are saying is that you just poofed into existence here." The bartender says.'
            )
        elif response1 == "b":
            if castMember["species"] == "Golem":
                print(
                    "You're a golem made by Them. You don't need shelter. The bartender says."
                )
            else:
                print("Fair. The bartender says.")
        else:
            print(purple("-҉͍͕͇̘̘̜̪͈̳̦̟̟͚̝͈̗̥̖̄͗͑͆̂͆̄́̊̀̂̈́͒ͅͅ-̸̙̳̯̜̩͓̞̖̭̣̦͈̤͚̭̫͚̪͉̳̯̂̉̎̋͆̇̀̇̑̐̓̂̆̉ͅ-̸͖͍̞͈͉͔̦͔̱͙͈͚̳̯̲͙͉͚͔̟̮̲̱̉̋̑͋̇̔̈̒̒̇̒̆̊́̍́́̒̐̄͐̀-҉̭̰̫͍̘͈̞̘̟̳̪̬̤̮̖̖̯͔̇͆̎͗̎͛͌̈́̅̈̉͗́̑̈́̈ͅE̷͖̯̫̩̙̯̳̤̝͔̫̝͓̖̳̭̜̮̦̓́̐̽̇̏̈́́̈̌̎̉̏̔̈̚R҉̲̭̙̲͙͍̝͚̙͓̫̫̖̠̏̋̿́̐̂͋̇̈̔̔̾́R̸̘̰̣̯̩͎̫̜͚͕̰̟̟̬͚̎͛̓̾̈́̎̌̈̔̒͑̑̃͐͛̋͛̚Ö̷̭͈̘̱͈̤͖̪̳̫̥̞̠̑̍̿̓̃̈́͗̓̎͂̾̆͋̊̏̈̀̓̈Ȓ̵͚̙̱̲͉̞̫̦͙̫̜̠̦̝̫̣͍͖̩̩͑̆̃̌̂͐̒̊̂̌̎͂̀͐ͅ-҈͔̱̞͍̟̱͚̳͓̟̠̤̩̜̍̀͆͂̑̎̍͌̌̓̃̆͑̒̋-҉̙̖̤̪̰͎̦̜̟̲̳͇̊̽́͗̿̑̽̾̓̒͂́̀̏̋̿̋̈̀̂-̷͇̭̩͉̩̗͕͔̜̣͔̜̳̣͕̳̜͚͙̲͕̂̋̀̒̀̅͊̄̍̎̓́͑́̇͛͗͋̓͆̒͋̈-̵̯̤̘̭̯̥̗̝̜̘̪̠̯̋͐̋͊́̍͆̎̐̃͋̑̽̈̽̀͋̋̓́"))

    if response == "2":
        print(
            '"By void, this devil acts like thsey have no clue what I mean." It seems you chose the wrong words.'
        )
    if response == "3":
        print("The bartender seems to be shocked by your acceptance of his words.")
        print("You're really not going to kill me? The owner asks confused.")
        print("What do you say?")
        print("1C. Why would I?")
        print("1D. It doesn't help me, so why would I bother?")
        print("1E. I don't kill.")
        response2 = input("Select a letter C-E: ").lower()
        if response2 == "c":
            print('"Since you\'re a demon." The bartender says.')
            print('"What\'s your name?" You ask the bartender.')
            print('"My name is Xenit." The bart- Xenit says')
        if response2 == "d":
            print("The bartender grabs a sword from an nearby shelf.")
            response
        if response2 == "e":
            print('"You\'re actually leaving... without burning down the building." The bartender says.')
            print('"Wait!? I never got your name."')
            print('My name is', castMember["name"])
        else:
          random_error()
    else:
      random_error()


response()
