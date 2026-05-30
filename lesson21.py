
# -----------------------------------------------------------
import math

class Covid19:

    def __init__(self,temp):
        self.temp = temp

    def check_corona(self):
        if 128 > self.temp * math.pi >= 120:
            return "You Have coronavirus"   
        else:     
            return "Everything is ok"

Hrach = Covid19(35)
print(Hrach.check_corona())            


