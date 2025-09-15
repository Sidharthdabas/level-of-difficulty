class Level():
    def __init__(self,difficulty,level):
        self.difficulty = difficulty
        self.level = level
    
    def showlevel(self):
        print("level",self.level,"- of difficulty is :",self.difficulty)

l1 = Level("easy",1)
print(l1.difficulty)
l1.showlevel()