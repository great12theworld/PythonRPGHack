class phantomRouteEvents:
    def __init__(self, player, print_cool, minigame_type_word, minigame_guess_the_number):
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
                    self.print_cool("\nYou straighten your tuxedo, shine your shoes, spray your best fragrance, and enter the limo that the Initiative brought to the door of your wonderful mansion.")
                    self.print_cool("\nAs you enter the party you are met with a short large man, dressed appropriatly for the event.")
                    self.print_cool("\nHe flashes a glance at you as if you dont belong and avoids your presence.")
                    self.print_cool("\nAs the night continues, dances unfold, parties play out and you see smiles all around.")
                    self.print_cool("\nIgnoring the strange man from the beginning you begin to enjoy yourself. Enjoy the night.")
                    self.print_cool("\nYou feel free, for the first time in a long time.")
                    self.print_cool("\nThen...")
                    self.print_cool("\n\nSomething feels wrong. Different. Something is happening.")
                    self.print_cool("\nYou notice changes in peoples behaviors, small changes in body movement within the general crowd.")
                    self.print_cool("\nYou think back to the strange man and wonder if he had anything to do with this.")
                    self.print_cool("\nA sudden crowd rushes from their seats in the bar, a large commotion is caused with yelling and a collective want for exit. The commotion causes the general public to move out and away from the building.")
                    self.print_cool("\nMore and more people follow, not wanted to be caught in whatever could be causing this mess.")
                    self.print_cool("\nYou decide to do something.\n\n")
                    while True:
                        choice2 = input("(1): Try and find the strange man who greeted you\n(2): Leave the party\n(3): Move towards the crowd  ")
                        if choice2 == "1":
                            self.print_cool("\nYou try and find the strange man from before.")
                            self.print_cool("\nAs you walk through the incredibly large hall you notice the man sitting on a balcony, watching the commotion using theatre glasses.")
                            self.print_cool("\nYou bolt up the stairs and reach the doors leading to the balcony.")
                            self.print_cool("\nYou push the doors open and see him sitting in the same position with a table followed with an empty chair in front of him.")
                            self.print_cool("\nYou take a seat.")
                            self.print_cool("\nMark - 'Hello I'm mark.' ")
                            self.print_cool("\nMark - 'Why did you come up here? and for me spesifically at that.'")
                            self.print_cool("\n\n You respond: ")
                            self.print_cool("\n(1): 'Why are you looking at the people down there?'\n(2) 'Do you know whats happenning down there?'\n(3) Shove and threaten him to tell you everything he knows.\n(4) Leave the balcony")
                            while True:
                                choice3 = input("(1), (2), (3), or (4)")
                                if choice3 == "1":
                                    self.print_cool("\nMark - Because I know what they are running from.")
                                    self.print_cool("\n'And what would that be?'")
                                    self.print_cool("\nMark - 'Initiative released a new project. A powerful project. One strong enough to stop even you. Yes, yes, I know who you are oh big mighty phantom' he chuckles.")
                                    self.print_cool("\nMark - 'The Initiative doesnt like you very much. In fact they sent you here to take you down. Your expertise with hacking is what led to this.'")
                                    self.print_cool("\nMark - 'They think you'll go rouge. Im only telling you because its too late for me. Far too late. Initiative has a chip inside me that'll disable my heart.'")
                                    self.print_cool("\nMark - 'They have told me my death date. Only 10 minutes from now, just enough time to see this unfold.'")
                                if choice3 == "2":
                                    self.print_cool("\nMark - 'Yes. Since the Initiative lost control of Ruby, a program that attepmtps to integrate everyone into itself, they have begun to take out threats to the project while they try to contain Ruby.'")
                                    self.print_cool("\nMark - 'Down there Ruby is simply playing with the people. For now. Light scares, flashing lights, no cyber damage.'")
                                    self.print_cool("Mark - 'Should she want to do worse, everyone in here would be dead. Maybe even you. Phantom.'")
                                if choice3 == "3":
                                    self.print_cool("\nMark - 'WOAH there buddy, lets calm down. we dont need to get violent.'")
                                    self.print_cool("\nMark - 'Im willing to communicate with you.'")
                                    self.player.karma -= 1
                                if choice3 == "4":
                                    self.print_cool("\nYou exit the balcony and move downstairs.")
                                    break
                            choice2 = "3"
                            break
                            
                        if choice2 == "2":
                            self.print_cool("\nYou exit the party and return to your home, safe, away from any potential danger.")
                            break
                        if choice2 == "3":
                            self.print_cool("\nYou move towards the exiting crowd and try to understand whats going on.")
                            self.print_cool("\nAs you move towards the crowd you begin towards the crowd you see the lights flicker behind them above the bar.")
                            self.print_cool("\nThe people yell and screm running away.")
                            self.print_cool("\nYou have to come to the decision between running away with the crowd or investigating.")
                            while True:
                                choice4 = input("\n(1): Run away with the crowd. (2): Investigate the lights")
                                if choice4 == "1":
                                    self.print_cool("\nYou exit the party and return to your home, safe, away from any potential danger.")
                                if choice4 == "2":
                                    self.print_cool("\nYou move closer into the bar from which all the people are running from.")
                                    self.print_cool("\nThe lights go out in the already dimly lit bar, now emptied of people. A display of different drinks are set half empty across the bar.")
                                    self.print_cool("\nThe lights begin to fliciker violently on and off, an increasingly loud hum eminates from the jukebox in the corner.")
                                    self.print_cool("\nYou see a ghost like figure almost that appears directly in front of you between flickers, sitting on the bar.")
                                    self.print_cool("\nShe looked like she was laughing in betwen the frames of light.")
                                    self.print_cool("\nA distorted voice comes from the figure,  'HAHAHA, did you see how they reacted' she continues to laugh")
                                    self.print_cool("\n ?? - 'I cant imagine being one of those lol.'")
                                    self.print_cool("\nYou question her intentions. Unsure whether she intends to harm people or not.")
                                    self.print_cool("\nShe doesnt seem inhently harmful.")
                                    self.print_cool("")
                    break
                if choice1 == "2":
                    self.print_cool("This year was uneventful. You eat, sleep, work, repeat. This year causes you no change in any stats.")
                    self.player.initiativeWinterParty == False
                    break
        else:
            self.print_cool("This year was uneventful. You eat, sleep, work, repeat. This year causes you no change in any stats.")

