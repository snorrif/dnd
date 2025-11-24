import random
from teningur import Teningur

d20 = Teningur(20)  



def skaðir(skaðtakari,skaði ):
    print("{} tekur {} í skaða".format(skaðtakari["name"], skaði))
    skaðtakari["hp"] += -(skaði)
    print("{} er nu með {} í hp".format(skaðtakari["name"], skaðtakari["hp"]))

def combat(player, ovinur):
    while player["hp"] > 0 and ovinur["hp"] > 0:
        # Player turn
        print("nú átt þú að gera")
        rul = input("Ýttu á r til þess að rulla hvort þú hittir: ")

        if rul == "r":
            roll = d20.kastaTening()
            roll += player["arasarbonus"]
            print(f"þú rullar {roll}")

            if roll >= ovinur["ac"]:
                print("þú nærð, nú skaði!")
                skaðit = Teningur(player["skaði"])   
                skaði = skaðit.kastaTening()         
                skaðir(ovinur, skaði)
            else:
                print("því miður, það er ekki nóg")

        
        if ovinur["hp"] <= 0:
            print(f"{ovinur['name']} fellur! Þú vinnur bardagann!")
            break

        
        print(f"nú er {ovinur['name']} að gera sína umferð")
        ovinurattack = d20.kastaTening()

        if ovinurattack >= player["ac"]:
            print(f"{ovinur['name']} nær að hitta þig, nú tekur þú skaða!")
            ovinurSkaðiT = Teningur(ovinur["skaði"])
            skaði = ovinurSkaðiT.kastaTening()
            skaðir(player, skaði)
        else:
            print(f"{ovinur['name']} nær ekki að hitta þig")

        if player["hp"] <= 0:
            print("þú fellur í bardaganum")
            break



def award_points(player, pts):
    """Bætir stigum við player['points'] og sýnir stöðuna."""
    player["points"] = player.get("points", 0) + pts
    print(f"{player['name']} fær {pts} stig. Samtals: {player['points']}")
    return player["points"]

def create_enemy(name, hp, ac, skaði):
    """Skilar nýju enemy dictionary (notað sem hjálparfall)."""
    return {"name": name, "hp": hp, "maxhp": hp, "ac": ac, "skaði": skaði}

def puzzle_challenge(player):
    """
    For-lúppa með þrjám tilraunum og djúpu nested-if (4 þrep).
    Tilgangur: gefa stig ef heppnast. Skilar True ef pass, False annars.
    """
    for attempt in range(1, 4): 
        roll = d20.kastaTening()
        print(f"Uppgáfa tilraun {attempt}: roll = {roll}")


        if roll >= 15:
            if player["class"] == "menneskju bardagamaður":
                if player.get("arasarbonus", 0) >= 2:
                    if player.get("points", 0) >= 0:
                        award_points(player, 10)
                        return True
                    elif player.get("points", 0) > -10:
                        award_points(player, 5)
                        return True
                    else:
                        print("Ekki nóg stig til að fullvissa niðurstöðu.")
                elif player.get("arasarbonus", 0) == 1:
                    award_points(player, 5)
                    return True
                else:
                    print("Tókst ekki vel fyrir klassann þinn.")
            elif player["class"] == "dvergar rainger":
                if roll % 2 == 0:
                    if attempt == 1:
                        if player.get("points", 0) < 50:
                            award_points(player, 7)
                            return True
                        elif player.get("points", 0) < 100:
                            award_points(player, 3)
                            return True
                        else:
                            print("Of mörg stig, engin aukast.")
                    elif attempt == 2:
                        award_points(player, 3)
                        return True
                    else:
                        print("Seinni tilraun tókst ekki fullkomnlega.")
                else:
                    print("Odd roll, misheppnað fyrir rainger.")
            else:
                award_points(player, 2)
                return True
        elif roll >= 10:
            print("Næstum tókst — færð smá stig.")
            award_points(player, 1)
        else:
            print("Mótlæti í þessari tilraun.")
    print("Uppgáfa misheppnað eftir þrjár tilraunir.")
    return False

def play_again():
    svar = input("Viltu spila aftur? (j/n): ").strip().lower()
    return svar == "j"


