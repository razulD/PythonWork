# 6. phone book
phonebook = {
    "Aziz": "+998901112233",
    "Malika": "+998935554411"
}

def add_contact(name, number):
    phonebook[name] = number
    print("Added:", name)

def find_contact(name):
    print(name + ":", phonebook.get(name, "Not found"))

def show_all():
    print("--- All contacts (" + str(len(phonebook)) + ") ---")
    for name, num in phonebook.items():
        print(name + ":", num)

add_contact("Dilshod", "+998977778899")
find_contact("Malika")
find_contact("Javlon")
show_all()
