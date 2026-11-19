import random
import numpy as np
import matplotlib.pyplot as plt

RUNLEN = 1000
MONEY = 100

class method:

    def __init__(self):
        self.bounds = [0,RUNLEN]
        self.moneyList = []
        self.wins = 0
        self.losses = 0
        self.won = None
        self.gamble()

    def gamble(self):
        money = MONEY
        for i in range(RUNLEN+1):
            if random.randint(0,1):
                self.moneyList.append(money*2)
                self.won = True
                self.wins += 1
            else:
                self.moneyList.append(money/2)
                self.won = False
                self.losses += 1
            money = self.moneyList[i]

class makeplot:

    def __init__(self, me):
        self.me = me
        self.x = []
        self.y = []
    

    def generateAxis(self):
        for i in range(RUNLEN+1):
            self.x.append(i)
            self.y.append(me.moneyList[i])

    def generatePlot(self):
        plt.plot(self.x,self.y)
        plt.xlabel('Run number')
        plt.ylabel('Money')
        plt.title('Gambling')
        plt.tight_layout()
        plt.savefig('Gamblers')

    def run(self):
        self.generateAxis()
        self.generatePlot()
        print(self.y[-1], me.wins,me.losses)


        
me = method()
mp = makeplot(me)

def main():
    mp.run()

main()