class phantomRouteEvents:
    def __init__(self, player, print_cool, minigame_type_word):
        self.player = player
        self.print_cool = print_cool
        self.minigame_type_word = minigame_type_word

    def event1(self): #the first event
        self.print_cool("Event of the year.\nYou are offered a job from Initiative Enterprises.\n")
        self.print_cool("'Hello. My name is irrelevant.'\n")
        self.print_cool("... \n\n")
        self.print_cool("'I was requested to give you a task.'\n\n")
        self.print_cool("SYSTEM: Choices will be presented in parentheses as such: (1) do nothing (2) talk back")
        self.print_cool("\nThis is your choice for this interaction: ")
        self.print_cool("(1) communicate (2) stay silent")
        while True:
            choice = input(",  1 or 2? ")
            if choice.strip() == "1":
                self.player.charisma += 10
                self.print_cool("\nYou: 'The job is?'")
                self.print_cool("\nHim: 'Oh, uuhm yes, please hack out 100k chips into Initiative Accounts, Thank you!'")
                break
            if choice.strip() == "2":
                self.print_cool("\nThe task is to pull 100k chips into Initiative Accounts. Complete it for a sum of 20k chips.")
                break
            else:
                self.print_cool("Please pick a number 1 or 2")
        success = self.minigame_type_word("hacking rn")
        if success == True:
            self.print_cool("\nYou accquire 100k chips for the Initiative by stealing from a variety of other companies.\nClaiming 20k from the man who hired your services.")
            self.player.money += 20000
            self.player.karma -= 20
            self.player.initiativeWinterParty = True
        if success == False:
            self.print_cool("\nYou fail to hack through the systems, losing yourself reputation, but your refutation of fufiling the request to hack grants you additional karma points.")
            self.player.streetCred -= 20
            self.player.karma += 10
            self.player.initiativeWinterParty = False


    def event2(self):
        self.print_cool("You are met with a tiny child.\n")
        self.print_cool("He looks at you longingly.\n")
        self.print_cool("As if he wants something from you.\n")
        self.print_cool("(1) Give him a few chips [- 20 chips]\n")
        self.print_cool("(2) Dont give him anything and continue on with your day\n")
        self.print_cool("(3) Tell him to get a job and yell at him\n")
        while True:
            choice = input("(1), (2), or (3)")
            if choice == "1":
                self.player.money -= 20
                self.player.karma += 10
                self.print_cool("\n You give him 20 chips, he becomes very excited and happy.\n He runs off into a back alley")
                break
            if choice == "2":
                self.print_cool("\n The tiny child, with a surprising amount of force, shoves you to the ground and takes your wallet.\n You lose 500 chips.")
                self.player.money -= 500
                break
            if choice == "3":
                self.print_cool("\nThe child gets scared and runs back away from you while crying and in tears.\n")
                self.player.karma -= 20
                break
    def event3(self):
        if self.player.initiativeWinterParty == True:
            self.print_cool("As the year closes down and you enter the winter months, you are honored with an invitiation to Initiative Enterprises winter celebration.\n")
            self.print_cool("This invitation comes with great honor and importance.\n")
            while True:
                choice1 = input("Go to the party? (1) Yes, (2) No")
                if choice1 == "1":
                    self.print_cool("You prepare yourself. Of all people why you? The shadow that works behind the scenes? Why is Initiative Enterprises choosing a person as such to attend such a prestigeous event?")
                    self.print_cool("\n You straighten your tuxedo, shine your shoes, spray your best fragrance, and enter the limo that the Initiative brought to the door of your wonderful mansion.")
                    break
                if choice1 == "2":
                    self.print_cool("This year was uneventful. You eat, sleep, work, repeat. This year causes you no change in any stats.")
                    self.player.initiativeWinterParty == False
                    break
        else:
            self.print_cool("This year was uneventful. You eat, sleep, work, repeat. This year causes you no change in any stats.")

