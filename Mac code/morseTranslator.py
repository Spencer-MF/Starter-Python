import string

class morseDict:

    def __init__(self):
        self.morseCode = []
        self.createMorseCodeList()

    def createMorseCodeList(self):
        mc = ['.-', '-...', '-.-.',
              '-..', '.', '..-.', 
              '--.', '....', '..', 
              '.---', '-.-', '.-..', 
              '--', '-.', '---', 
              '.--.', '--.-', '.-.', 
              '...', '-', '..-', 
              '...-', '.--', '-..-', 
              '-.--', '--..', '-----', 
              '.----', '..---', '...--', 
              '....-', '.....', '-....', 
              '--...', '---..', '----.', 
              ' ', '/']
        self.morseCode = mc

class charicters:

    def __init__(self, md):
        self.md = md
        self.letter = None
        self.letterToCode = {}
        self.codeToLetter = {}
        self.populate()

    def populate(self):
        self.letter = list(string.ascii_lowercase)
        for i in range(10):
            i+1
            self.letter.append(str(i))
        self.letter.append(' ')
        self.letter.append('.')

        for j in range(len(self.letter)):
            self.letterToCode[self.letter[j]] = md.morseCode[j]
            self.codeToLetter[md.morseCode[j]] = self.letter[j]

class inout:

    def __init__(self):
        self.stringToTranlate = str

    def askUser(self, switch):
        match switch:
            case 'Code':
                self.stringToTranlate = str(input('What would you like to translate into morse code?\n'))
            case 'Text':
                self.stringToTranlate = str(input('What morse code would you like to turn into english?\n'))
            case 'Detect':
                self.stringToTranlate = str(input('What would you like to translate?\n'))

class toFile:

    def __init__(self):
        pass

class convert:

    def __init__(self, ch, io):
        self.ch = ch
        self.io = io
        self.ltc = ch.letterToCode
        self.ctl = ch.codeToLetter

    def textparse(self, userInput):
        userInput = list(userInput)
        return userInput
    
    def codeparse(self, userInput):
        userInput = userInput.split(' ')
        return userInput
    
    def translateToCode(self):
        userList = self.textparse(io.stringToTranlate)
        translatedList = []
        for i in range(len(userList)):
            translatedList.append(self.ltc[userList[i]])
            translatedList.append(' ')
        return translatedList
    
    def translateToText(self):
        userList = self.codeparse(io.stringToTranlate)
        translatedList = []
        for i in range(len(userList)):
            if userList[i] != '':
                translatedList.append(self.ctl[userList[i]])
            elif i%2 == 0:
                translatedList.append(' ')
        return translatedList

    def detectLetter(self):
        if io.stringToTranlate[0] in ch.letter:
            return True
        return False

class master:

    def __init__(self, con, io):
        self.con = con
        self.io = io
        self.displayToTerminal = True
        self.ran = False

    def control(self):
        switch = int(input( '1) Translate english to morse \n' \
                            '2) Translate morse to english \n' \
                            '3) detect \n'))
        match switch:
            case 1:
                self.toCode()
                self.ran = True
            case 2:
                self.toText()
                self.ran = True
            case 3:
                self.Detect()
                self.ran = True
        if not self.ran:
            print('Input error')

    def Detect(self):
        io.askUser('Detect')
        if con.detectLetter():
            output = con.translateToCode()
        else:
            output = con.translateToText()
        output = ''.join(output)
        if self.displayToTerminal:
            print(output)

    def toCode(self):
        self.converter('Code', con.translateToCode)
    
    def toText(self):
        self.converter('Text', con.translateToText)
    
    def converter(self, toWhat, withWhat):
        io.askUser(toWhat)
        output = withWhat()
        output = ''.join(output)
        if self.displayToTerminal:
            print(output)
  

md = morseDict()
ch = charicters(md)
io = inout()
con = convert(ch, io)
tf = toFile()
ma = master(con, io)

def main():
    ma.control()

main()