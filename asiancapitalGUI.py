"""
Program: asiancapitalGUI.py
Author: Brian Erick Benbinuto
Date Created: May 29, 2023
This program tests the knowledge of users about the capitals of the different Asian countries.
"""

import random
from breezypythongui import EasyFrame

class AsianCapital(EasyFrame):

    def __init__(self):
        EasyFrame.__init__(self, title = "Asian Capitals Game", width = 350, height = 350)

        self.intro = "Welcome to Asian Capitals Game"
        self.message = self.addLabel(text = self.intro, row = 0, column = 0, columnspan = 2)
        self.usernameButton = self.addButton(text = "Username", row = 1, column = 0, columnspan = 2, command = self.userName)

        self.eastAsianButton = self.addButton(text = "East Asia", row = 2, column = 0, columnspan = 2, state = "disabled", command = self.eastAsia)
        self.southAsianButton = self.addButton(text = "South Asia", row = 3, column = 0, columnspan = 2, state = "disabled", command = self.southAsia)
        self.southEastAsianButton = self.addButton(text = "Southeast Asia", row = 4, column = 0, columnspan = 2, state = "disabled", command = self.southEastAsia)
        self.westAsianButton = self.addButton(text = "West Asia", row = 5, column = 0, columnspan = 2, state = "disabled", command = self.westAsia)
        self.northAsianButton = self.addButton(text = "North Asia", row = 6, column = 0, columnspan = 2, state = "disabled", command = self.northAsia)
        self.exitButton = self.addButton(text = "Exit", row = 7, column = 0, columnspan = 2, state = "disabled", command = self.exit)

        self.label = self.addLabel(text = "Created by Brian Erick Benbinuto", row = 8, column = 0, columnspan = 2)    
    
    def userName(self):
        self.name = self.prompterBox(title = "Username", promptString = "Your username:")
        self.message["text"] = self.intro + ", " + self.name + "!"
        self.usernameButton["state"] = "disabled"
        self.eastAsianButton["state"] = "normal"
        self.southAsianButton["state"] = "normal"
        self.southEastAsianButton["state"] = "normal"
        self.westAsianButton["state"] = "normal"
        self.northAsianButton["state"] = "normal"
        self.exitButton["state"] = "normal"

    def game(self):

        while self.countryToCapital:
            country = random.choice(list(self.countryToCapital.keys()))
            self.countryUpperCase = country.upper()

            capital = self.countryToCapital[country]
            self.capitalUpperCase = capital.upper() 

            self.answer = self.prompterBox(title = "Asian Capital Game", promptString = "What is the capital of " + self.countryUpperCase + "?")
            self.answerUpperCase = self.answer.upper()

            self.numberOfGuess = 0

            while self.answerUpperCase != self.capitalUpperCase and self.numberOfGuess < 2:
                self.answer = self.prompterBox(title = "Asian Capital Game", promptString = "Try again.\n\n" + \
                                           "What is the capital of " + self.countryUpperCase + "?")
                self.answerUpperCase = self.answer.upper()
                self.numberOfGuess += 1

            if self.answerUpperCase == self.capitalUpperCase:
                self.messageBox(title = "Asian Capital Game", message = "That's right!\n\n" + \
                                                                "The capital of " + self.countryUpperCase + " is " + self.capitalUpperCase)
                del self.countryToCapital[country]
            elif self.answerUpperCase != self.capitalUpperCase:
                self.messageBox(title = "Asian Capital Game", message = "You've lost your chances!\n\n" + \
                                                                "The capital of " + self.countryUpperCase + " is " + self.capitalUpperCase)
                del self.countryToCapital[country]

    
    def eastAsia(self):
    

       self.countryToCapital = {"China":"Beijing",
                        "Japan":"Tokyo",
                        "North Korea":"Pyongyang",
                        "South Korea":"Seoul",
                        "Mongolia":"Ulaanbaatar",
                        "Taiwan":"Taipei"}
       
       self.game()
    
    def southAsia(self):

        self.countryToCapital = {"India":"New Delhi",
                        "Bangladesh":"Dhaka",
                        "Pakistan": "Islamabad",
                        "Bhutan": "Thimphu",
                        "Sri Lanka": "Sri Jayawardenepura Kotte"}
        
        self.game()
    
    
    def southEastAsia(self):

        self.countryToCapital = {"Philippines": "Manila",
                        "Indonesia": "Jakarta",
                        "Malaysia":"Kuala Lumpur",
                        "Brunei":"Bandar Seri Begawan",
                        "Vietnam":"Hanoi",
                        "Thailand":"Bangkok",
                        "Laos":"Vientiane",
                        "Cambodia":"Phnom Penh",
                        "Myanmar":"Naypyidaw",
                        "East Timor":"Dili",
                        "Singapore": "Singapore"}
        
        self.game()
    
    def westAsia(self):

        self.countryToCapital = {"Bahrain":"Manama",
                       "Iran":"Tehran",
                        "Iraq":"Baghdad",
                        "Israel":"Jerusalem",
                        "Jordan":"Amman",
                        "Kuwait":"Kuwait",
                        "Lebanon":"Beirut",
                        "Oman":"Muscat",
                        "Qatar":"Doha",
                        "Saudi Arabia":"Riyadh",
                        "Syria":"Damascus",
                        "United Arab Emirates":"Abu Dhabi",
                        "Yemen":"Sanaa",
                        "Afghanistan":"Kabul"}
        
        self.game()
    
    def northAsia(self):

        self.countryToCapital = {"Kazakhstan":"Nur-Sultan",
                        "Uzbekistan":"Tashkent",
                        "Turkmenistan":"Ashgabat",
                        "Kyrgyzstan":"Bishkek",
                        "Tajikistan":"Dushanbe",
                        "Azerbaijan":"Baku",
                        "Georgia":"Tbilisi",
                        "Armenia":"Yerevan"}
        
        self.game()
    
    def exit(self):
        quit()
        
def main():
    AsianCapital().mainloop()

if __name__ == "__main__":
    main()