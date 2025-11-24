import random
from teningur import Teningur
from myfunctions import combat, skaðir, award_points, puzzle_challenge, play_again, create_enemy

d20 = Teningur(20)

varulfur = {
    "name": "Varúlfur",
    "hp": 30,
    "maxhp": 30,
    "ac": 10,
    "skaði": 10  
}
trollið = {
    "name": "trollið",
    "hp": 50,
    "maxhp": 50,
    "ac": 12,
    "skaði": 15  
}

def skapaCharecter():
    while True:
        print("velcomin i þetta ævintiri ævintiramaður")
        print("first eru það reglur sem þu þarft að hafa i huga i þessu ævintiri mjog oft i þessu ævintiri munt þu þurfa að velja valkostir muna birja a tolu svo : það er valmoguleiki þu þarft svo að velja bar velja innan þessa tala og þar sem þetta er agætlega einfalt ævintir þa virkar combat svona þu birjar rullar firir hvort þu hittir kastar svo skað tening ")
        classi = input("firsta spurning min er sú hvort ert þu 1 = eld gamal alfar galdrar maður eða 2 = kanski manneskja sem er bardaga maður eða 3 = dvergar rainger ")
        if classi == "1":
            print("ahh vel valið þu ert alfurin sem hefur verið að stutera galdra i morg ar arasirnr þinnar eru ")
            classOP = "alfar galdrar maður"
            hp = 20
            ac =12
            skaði =20
            arasarbonus =0
        elif classi == "2":
            print("oh hversu basic ahh alvena þu ert manneskja sem hevur verið i solder firir drotninguna i morg ar arasirnar þinar eru ")
            classOP = "menneskju bardagamaður"
            hp = 40
            ac=16
            skaði =12
            arasarbonus =2
        elif classi == "3":
            print("ahh rainger þu hefur eit laungum tima að veiða i naturini með boga arasirnar þinar eru ")
            classOP = "dvergar rainger"
            hp = 30
            ac=14
            skaði = 12
            arasarbonus=5
        else:
            print("þu verður að velja 1 2 eða 3")
            continue

        nafn = input("ok hvað heitir charecterin þinn : ")
        print(f"vel valið ok þannig þu ert {classOP} að nafninu {nafn} list þer vel a það")

        player = {
            "name": nafn,
            "class": classOP,
            "hp": hp,
            "maxhp":hp,
            "ac":ac,
            "bakpoki": ["matur", "vatn", "kort"],
            "skaði":skaði,
            "arasarbonus":arasarbonus,
            "points": 0          
        }
        print(player)

        again = input("viltu búa til annan karakter? (j/n): ").strip().lower()
        if again == "j":
            continue
        return player
def act1(playerc):
    print("ok, þetta ævintýri gerist á plánetunni Fayrune.")
    print(
        "Þú ert staddur í skógi fyrir utan borg sem heitir Bane, heimaborgin þín.\n"
        "Vegna skrítinna veikinda hefur þú verið sendur upp í fjöllin til að finna litch "
        "sem sagður er valda plágunni."
    )
    print()
    print("Leiðin upp fjallið klofnar:")
    print("1) Örugga leiðin – löng og þreyttandi, en lítið um hættu.")
    print("2) Stutta leiðin – beint upp bratta hlíð, þarft að treysta á kraftana þína (athletics).")

    val = input("Hvað velurðu? (1/2): ").strip()
    if val == "1":
        print("leiðin er laung þo þæinleg alter agætlega list, fair a ferð þegar þu ert rjett o kommin tekurðu eftir þvi að það er komin nott þu tekkur eftir þvi hversu flott tunglið er stort og fult eimit þa heirirðu eikvað gargla firir framan þig þu horfir a varulf en hann horfir lika a þig combat !!")
        award_points(playerc, 5)
        combat(playerc, varulfur)
        print("svo labbarðu að hellis opnuni")
        return playerc  
    else :
        print("leiðin er erfið langt klifur og aðrir hlutitr firir þer rullum athletics")
        roll = d20.kastaTening()
        print(f"þu rullaðir : {roll}")
        if playerc["class"]  == "menneskju bardagamaður":
            roll +=2
            
        elif playerc["class"]  == "dvergar rainger":
            roll +=3
        else:
            roll+=-1
        
        print("en þar sem þu ert {} þa verður rulla þin {}".format(playerc["class"], roll))

        if roll >10:
            print("þu nærð")
            print("þu skalar fjallið þegar þú er næstum þvi komin sjerðu læknir sem er fastur ")
            print("viltu hjalpa honum" )
            svar = input("y/n")
            if svar == "y":
                print("ja en gott að þu komst eg er að svelta hjer er sjens að þu getur gefið mer sma mat og vatn svo eg meigi komast i bane")
                print("þu gefur honum sopa af vatni og bita af matinum sem þu tokst með þer")
                print("hann gefur þer 3 lockpiks")
                playerc["bakpoki"].append("3 lock picks")
                print(playerc["bakpoki"])
                award_points(playerc, 10)
                print("svo labbarðu að hellis opnuni")
                return playerc  
            
            else:
                award_points(playerc, 5)
                print("svo labbarðu að hellis opnuni")
                return playerc  
            
        else:
            print("þvi miður er það ekki nó  ")
            
            print("þu ert að klifra þegar þú missir gripið dettur niður a stein og tekur 3hp i damige")
            skaðir(playerc ,3)
            print("þu stendur up eftir þetta fall þa hægist sma a þer")
            print(" þegar þu ert rjett o kommin tekurðu eftir þvi að það er komin nott þu tekkur eftir þvi hversu flott tunglið er stort og fult eimit þa heirirðu eikvað gargla firir framan þig þu horfir a varulf en hann horfir lika a þig combat !!")
            award_points(playerc, 3)
            combat(playerc, varulfur)
            print("svo labbarðu að hellis opnuni")
            return playerc  

def act2(playerc):
    print("þu ert komin inn i hellirin það er ekki mirkur ne er það bjart i firsta herbergi sem þu sjerð sjerðu herbergi með storu trolli sem er sovandi firir aftan það er opin hurð eingil sjerðu læsta hurð með eingum vorðum  ") 
    val =input("viltu 1: reina opna læstu hurðina 2:læðast framhja trollinu alt annað: gera arras a trollið ")
    if val == "1":
        print("þu labbarð að hurðini og sjerð að lasin er frekar illa farin")
        las = input("viltu 1: reina brjota hann altannað:reina að picka lockin")
        if las == "1":
            print("kikjum nu hvernig vel það geingur hja þer að brjota lassin")
            roll = d20.kastaTening()
            print(f"þu rullaðir : {roll}")
            if playerc["class"]  == "menneskju bardagamaður":
                roll +=3
                
            elif playerc["class"]  == "dvergar rainger":
                roll +=1
            else:
                roll+=0
            
            if roll >=12:
                print("þu nærð að brjota lassin")
                award_points(playerc, 8)
                return playerc
            else:
                print("lassin blikuðu ekki")
                award_points(playerc, 2)
                return playerc
        else:
            print("kikjum nu hvernig vel það geingur hja þer að opna lassin")
            roll = d20.kastaTening()
            print(f"þu rullaðir : {roll}")
            if playerc["class"]  == "menneskju bardagamaður":
                roll +=0
                
            elif playerc["class"]  == "dvergar rainger":
                roll +=3
            else:
                roll+=0
            
            if roll >=12:
                print("þu nærð að opna lassin")
                award_points(playerc, 8)
                return playerc
            else:
                print("þú gafst þig upp")
                award_points(playerc, 1)
                return playerc
    elif val == "2":
        if playerc["class"] =="alfar galdrar maður":
            print("þu notar tofra til þess að gera þig osinilegan")
            award_points(playerc, 12)
            return playerc
        else:
            print("þu reinir að læðast framhja rullaðu stelth")
            roll = d20.kastaTening()
            print(f"þu rullaðir : {roll}")
            if playerc["class"]  == "menneskju bardagamaður":
                roll +=0
                
            elif playerc["class"]  == "dvergar rainger":
                roll +=4
            else:
                roll+=0
            
            if roll >=12:
                print("þu læddist framhja")
                award_points(playerc, 10)
                return playerc
            else :
                print("þu nærð ekki að læðast framhja trollið vaknar")
                award_points(playerc, 2)
                combat(playerc, varulfur)
                return playerc
    else :
        print("þu ræðst a trollið")
        award_points(playerc, 5)
        combat(playerc, varulfur)
        return playerc







                
        
        
        



    




def main():
    while True:
        playerc = skapaCharecter()
        print("Created player:", playerc)
        print("act 1")
        act1(playerc)

        print("Þú finnur veg á milli acta sem krefst leiklistar (puzzle).")
        solved = puzzle_challenge(playerc)
        if solved:
            print("Þú leystir uppgöfu og færð verðlaun/stig.")
        else:
            print("Engin lausn, haldið þið áfram.")

        act2(playerc)

        if not play_again():
            print("Takk fyrir að spila.")
            break
    







if __name__ == "__main__":
    main()


