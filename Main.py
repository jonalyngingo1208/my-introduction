# Get to Know Me Program

def get_info():
    pet = "cat"
    full_name = "Jonalyn D.Gingo"
    nickname = "Joy"
    birthday = "12/08/2006"
    address = "Buhangin, Davao City"
    fav_song = "Die With a Smile - Bruno Mars"
    motivation = "My Family."
    support = "More time for activities."

    return pet, full_name, nickname, birthday, address, fav_song, motivation, support


def display_profile(pet, full_name, nickname, birthday, address, fav_song, motivation, support):
    if pet == "cat":
        print("cat")
    else:
        print("dog")

    print("=" * 50)
    print("         🌟 GET TO KNOW ME 🌟")
    print("=" * 50)

    print("🐾 Name       :", full_name, "/", nickname)
    print("🎂 Birthday   :", birthday)
    print("🏠 Address    :", address)
    print("🎵 Fav Song   :", fav_song)
    print("💪 Motivation :", motivation)
    print("🤝 Support    :", support)

    print("=" * 50)

    if pet == "dog":
        print("🐶 Thanks for getting to know me! 🐶")
    else:
        print("🐱 Thanks for getting to know me! 🐱")


# Main Program
pet, full_name, nickname, birthday, address, fav_song, motivation, support = get_info()
display_profile(pet, full_name, nickname, birthday, address, fav_song, motivation, support)