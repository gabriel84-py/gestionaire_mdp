import json
import random
import string
import hashlib

menu = """

Bonjour, bienvenue dans ton password manager !!!
Plusieurs options s'offrent a toi : 
1 - ajouter un mdp pour site
2 - changer un mdp pour un site
3 - voir la liste de mdp entière
4 - changer le mot de passe général
5 - générer un mdp fort pour un site
6 - voir le mdp d'un site
7 - quitter"""

with open("credentials.json", "r") as s:
    data = json.load(s)
general = data["passwd"]

with open("credentials.json", "r") as s:
    data = json.load(s)
clef = data["clef"]
clef_bytes = [ord(c) for c in clef]

def code_xor(a_encoder):
    a_encoder = [ord(c) for c in a_encoder]
    clef_full = (clef_bytes * (len(a_encoder) // len(clef_bytes))) + clef_bytes[:len(a_encoder) % len(clef_bytes)]
    return ''.join([chr(m ^ k) for m, k in zip(a_encoder, clef_full)])

def ajouter(site_1, mdp_1):
    mdp_1 = code_xor(mdp_1)
    with open("gestion.json", "r") as f:
        data = json.load(f)
    data[site_1] = mdp_1
    with open("gestion.json", "w") as d:
        json.dump(data, d, indent=4)

def changer_site(site_2, mdp_2):
    mdp_2 = code_xor(mdp_2)
    with open("gestion.json", "r") as f:
        data = json.load(f)
    data[site_2] = mdp_2
    with open("gestion.json", "w") as d:
        json.dump(data, d, indent=4)

def see_all():
    with open("gestion.json", "r") as f:
        data = json.load(f)
    for cle in data:
        data[cle] = code_xor(data[cle])
    print("\n")
    print(data)

def changer_general():
    global general
    for i in range(3):
        ancien = hasher(input("Donnes l'ancien stppp : "))
        if ancien == general:
            nouveau = hasher(input("Donnez le nouveau : "))
            confirm = hasher(input("Confirme en remttant le même : "))
            if nouveau == confirm:
                with open("credentials.json", "r") as f:
                    dat = json.load(f)
                dat["passwd"] = nouveau
                with open("credentials.json", "w") as d:
                    json.dump(dat, d, indent=4)
                print('okayyy')
                break
            else:
                print('nouveau != confirm')
        else:
            print('ancien != general')

def generer_passwd(site_3):
    for i in range(3):
        gen = string.ascii_lowercase
        mdp_3 = ''.join(random.choice(gen) for i in range(20))
        print("Mot de passe généré : " + mdp_3)
        user_input = input('vous convient-il ?   (o/n)   > ')
        if user_input == "o":
            mdp_3 = code_xor(mdp_3)
            with open("gestion.json", "r") as f:
                data = json.load(f)
            data[site_3] = mdp_3
            with open("gestion.json", "w") as d:
                json.dump(data, d, indent=4)
            print('Tuto ok !')
            break

def voir_un_seul(site_4):
    with open("gestion.json", "r") as f:
        data = json.load(f)
    try:
        print(code_xor(data[site_4]))
    except:
        print("mauvais site !")

def hasher(mdp):
    h = hashlib.sha256()
    h.update(mdp.encode('utf-8'))  # On encode le mot de passe en bytes
    return h.hexdigest()  # Retourne une chaîne hexadécimale

etat = 0

while True:
    if etat == 0:
        for i in range(3):
            user_in = hasher(input("Mot de passe général svp > "))
            etat = 0
            if user_in == general:
                etat = 1
                break
            else:
                print("wrong one !")
                etat = 0
    if etat == 0:
        break
    print(menu)
    user_choice = input("Choisis ton option > ")
    if user_choice == "7":
        break
    if user_choice == "1":
        ajouter(input("site : "), input("mdp : "))
    if user_choice == "2":
        changer_site(input("site : "), input("new mdp : "))
    if user_choice == "3":
        see_all()
    if user_choice == "4":
        changer_general()
        with open("credentials.json", "r") as s:
            data = json.load(s)
        general = data["passwd"]
    if user_choice == "5":
        generer_passwd(input("site : "))
    if user_choice == "6":
        voir_un_seul(input("site a voir : "))