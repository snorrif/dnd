import random
#nafn klasa á alltaf að vera með Stórum Staf.
class Teningur:


#ten er listabreyta sem geymir "grafíska" útfærslu á #teningshliðum - hliðar 1-20 eru útfærðar.
  ten=[""," \n 0  \n "]
  ten.append("0\n  \n 0 ")
  ten.append("0 \n 0 \n  0")
  ten.append("0 0\n  \n0 0")
  ten.append("0 0\n 0 \n0 0")
  ten.append("0 0\n0 0\n0 0")
  ten.append("0 0\n0 0\n0 0\n0")
  ten.append("0 0\n0 0\n0 0\n0 0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0")
  ten.append("0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0")
  
  def __init__(self, hlidar):
    self.hlidar=hlidar
    self.gildiTenings=random.randint(1,hlidar)

  def kastaTening(self):
    self.gildiTenings=random.randint(1,self.hlidar)
    print("%d hliða Teningnum var kastað og nú er gildi teningsins %d" %(self.hlidar,self.gildiTenings))
    print()
    self.grafiskurTeningur()
    return self.gildiTenings

  def gildiT(self):
    return self.gildiTenings
   
  def grafiskurTeningur(self):
    print("----")
    if self.gildiTenings <= len(self.ten) - 1:
      print(self.ten[self.gildiTenings])
    else:
      print(f"Teningurinn sýnir: {self.gildiTenings}")
    print("----\n")

