safe_ending = "GAME OVER - safe ending! Good for you! You escape unharmed and continue your life as it has always been"
good_ending = "GAME OVER - good ending! Good for you! You expose Mei, warn others, and become a cyber-safety advocate"
neutral_ending = "GAME OVER - neutral ending! Not bad! You escape Mei early, with a bit of casualties and unaware of how close you came to danger"
mixed_ending = "GAME OVER - mixed ending! I pity you. You escape but with emotional scars, learning a hard lesson"
bad_ending = "GAME OVER - bad ending! Good luck living, you will need it! You lose money, reputation, or get arrested for fraud"


#print the introduction speech
print("""
You are Haruki, a curious student who spends evenings chatting online. One night, a notification pops up: "Hi, I’m Mei. I saw your profile and thought you seemed kind. Can we talk?"
""")

#_______________________________________________________________________________________________________________________________________

#create a function for calling out the first interaction
def section_1():
    #let the user input a word for the question
    int_1 = input("""
Do you...

"Chat" with Mei 
"Ignore" the message 
"Report" the account
""")
    #if the user entered "Chat", then continue the game using the 2nd function
    if int_1 == "Chat":
        print("You think 'Great!'. You have been meaning to be in a relationship! But something tells you this is very strange...")
        section_2()
    #if the user entered "Ignore", then end the game and enter the specific ending
    elif int_1 == "Ignore":
        print("Of course, you would never trust someone online!")
        print(safe_ending)
    #if the user entered "Report", then end the game and enter the specific ending
    elif int_1 == "Report":
        print("You are scared of women and Mei, to say the least... So you report her!")
        print(safe_ending)
    #if the user does not enter any of these 3 responses, place them in a loop until they enter the appropriate choice 
    else:
        while int_1 != "Chat" and int_1 != "Report" and int_1 != "Ignore":
            print("Your answer does not fit any of the 3 responses above. Try again!")
            int_1 = input("""
Do you...

"Chat" with Mei 
"Ignore" the message 
"Report" the account
""")
            if int_1 == "Chat":
                print("You think 'Great!'. You have been meaning to be in a relationship! But something tells you this is very strange...")
                section_2()
            elif int_1 == "Ignore":
                print("Of course, you would never trust someone online!")
                print(safe_ending)
            elif int_1 == "Report":
                print("You are scared of women and Mei, to say the least... So you report her!")
                print(safe_ending)
#____________________________________________________________________________________________________________________________________________

#create a function for calling out the second interaction
def section_2():
    #print the continuation of the story
    print("Mei quickly grows affectionate, complimenting you and asking personal questions that you might think about...")
    #let the user input a word for the question
    int_2 = input("""
Do you…

"Share" your real name and city 
"Lie" and give fake details 
"Refuse" to answer
""")
    #if the user entered "Share", then continue the game using the 3rd function
    if int_2 == "Share":
        print("You think 'Close people need to know everything!'. However, your risk of being scammed increases.")
        section_3()
    #if the user entered "Lie", then continue the game using the 3rd function
    elif int_2 == "Lie":
        print("Your choice protects you and your data, but may cause suspicion later")
        section_3()
    #if the user entered "Share", then end the game and enter the specific ending
    elif int_2 == "Refuse":
        print("Mei insists, testing your trust. However, you have a strong core, so she gives up and the next day - her account is gone!")
        print(safe_ending)
    #if the user does not enter any of these 3 responses, place them in a loop until to enter the appropriate choice
    else:
        while int_2 != "Share" and int_2 != "Lie" and int_2 != "Refuse":
            print("Your answer does not fit any of the 3 responses above. Try again!")
            int_2 = input("""
Do you…

"Share" your real name and city 
"Lie" and give fake details 
"Refuse" to answer
""")    
            if int_2 == "Share":
                print("You think 'Close people need to know everything!'. However, your risk of being scammed increases.")
                section_3()
            elif int_2 == "Lie":
                print("Your choice protects you and your data, but may cause suspicion later")
                section_3()
            elif int_2 == "Refuse":
                print("Mei insists, testing your trust. However, you have a strong core, so she gives up and the next day - her account is gone!")
                print(safe_ending)            

#___________________________________________________________________________________________________________________________________________________________
                
#create a function for calling out the third interaction
def section_3():
    #print the continuation of the story
    print("After a few days, Mei says she wants to visit you but needs help with travel costs.")
    #let the user input an integer for the question
    int_3 = int(input("How much can you send me?: "))
    #if the user entered a number above 75, then end the game and enter the specific ending
    if int_3 > 75:
        print("You are scammed of your life savings and very unhappy after Mei blocks you")
        print(bad_ending)
    #if the user entered a number above or equal to 50 and less than or equal to 75, then continue the game using the 4th function
    elif int_3 >= 50 and int_3 <= 75:
        print("Mei is pleased, scam continues with high risk.")
        section_4()
    #if the user entered a number below 50, then continue the game using the 4th function        
    else:
        print("Mei is annoyed, but the story continues with low trust.")
        section_4()

#create a function for calling out the fourth interaction
def section_4():
    #print the continuation of the story
    print("Mei claims she is trapped overseas and needs urgent help.")
    #let the user input a word for the question
    int_4 = input("""
Do you…

"Offer" to call the embassy
"Send" more money 
"Block" her account
"Ask" for proof
""")
    #if the user entered "Offer", then continue the game using the 5th function
    if int_4 == "Offer":
        print("Mei resists, saying only you can help. However, you still resist, so she ignores you for a while... Women are so hard to deal with!")
        section_5()
    #if the user entered "Send", then continue the game using the 5th function    
    elif int_4 == "Send":
        print("Going deeper into the scam... You should be careful!")
        section_5()
    #if the user entered "Block", then end the game and enter the specific ending
    elif int_4 == "Block":
        print("You escaped Mei and her lies, but you lost some money in the process")
        print(neutral_ending)
    #if the user entered "Ask", then continue the game using the 5th function
    elif int_4 == "Ask":
        print("She sends fake documents and you easily believe her. Do you need glasses?")
        section_5()
    #if the user does not enter any of these 4 responses, place them in a loop until to enter the appropriate choice
    else:
        while int_4 != "Offer" and int_4 != "Send" and int_4 != "Block" and int_4 != "Ask":
            print("Your answer does not fit the 4 responses above. Try again!")
            int_4 = input("""
Do you…

"Offer" to call the embassy
"Send" more money 
"Block" her account
"Ask" for proof
""")
            if int_4 == "Offer":
                print("Mei resists, saying only you can help. However, you still resist, so she ignores you for a while... Women are so hard to deal with!")
                section_5()
            elif int_4 == "Send":
                print("Going deeper into the scam... You should be careful!")
                section_5()
            elif int_4 == "Block":
                print("You escaped Mei and her lies, but you lost some money in the process")
                print(neutral_ending)
            elif int_4 == "Ask":
                print("She sends fake documents and you easily believe her. Do you need glasses?")
                section_5()

#__________________________________________________________________________________________________________________________________________________________________________
                
#create a function for calling out the fifth interaction
def section_5():
    import random
    #print the continuation of the story
    print("Mei now pressures you emotionally: 'If you love me, prove it. I’ll be deported soon.'")
    #create a variable for making a random amount of days
    random_days = random.randint(3, 30)
    #create a variable for making a random sum of money
    random_money = random.randint(1, 1000)
    #print the explanation of the next question and how to answer
    print("P.S. For the following question, you will have to enter an amount of money based on your random luck!")
    #let the user enter a decimal for the question
    int_5 = float(input(" 'There are " + str(random_days) + " days until I’m deported. How much money can you raise?' "))
    #if the user entered a decimal less than the random amount of money, then continue the game using the 6th function  
    if int_5 < random_money:
        print("You succeed, but still trapped in the sca- RELATIONSHIP! At least you can continue talking to Mei!")
        section_6()
    #if the user entered a decimal equal to or more than the random amount of money, then end the game and enter the specific ending
    else:
        print("Authorities catch you sending lots of money, you are in real trouble! Sadly, you get caught and get arrested...")
        print(bad_ending)

#__________________________________________________________________________________________________________________________________________
        
#create a function for calling out the sixth interaction
def section_6():
    #print the continuation of the story
    print("Your friend, Yoshioka, warns you about romance scams. You start doubting Mei... Was it all a lie?")
    #let the user enter a word for the question
    int_6 = input("""
Do you…

"Investigate" her photos
"Trust" her anyway, love is based on trust, after all!
"Confess" to your family
"Keep" it secret, you know the way out yourself
""")
    #if the user entered "Investigate", then end the game and enter the specific ending
    if int_6 == "Investigate":
        print("You reverse research and it is revealed that she has stolen images of people's faces")
        print("Later, you find out that Mei is actually a 40 year old African male! You are traumatized and block her. But now you are free and decided to pursue teaching in Romance Scams!")
        print(good_ending)
    #if the user entered "Trust", then continue the game using the 7th function
    elif int_6 == "Trust":
        print("Scam continues... What are you thinking?!")
        section_7()
    #if the user entered "Confess", then end the game and enter the specific ending
    elif int_6 == "Confess":
        print("You confess to your family and Yoshioka about your fishy relationship with Mei. Fortunately, your brother, who is an IT company manager helps you out!")
        print("Turns out that Mei is actually a 40 year old African male! You are traumatized and block her. However, your family and Yoshioka are there to comfort you - how sweet!")
        print(neutral_ending)
    #if the user entered "Keep", then continue the game using the 7th function
    elif int_6 == "Keep":
        print("You are in risk of losing your status and money!")
        section_7()
    #if the user does not enter any of these 4 responses, place them in a loop until to enter the appropriate choice
    else:
        while int_6 != "Investigate" and int_6 != "Trust" and int_6 != "Confess" and int_6 != "Keep":        
            print("Your answer does not fit the 4 responses above. Try again!")
            int_5 = input("""
Do you…

"Investigate" her photos
"Trust" her anyway
"Confess" to your family
"Keep" it secret
""")
            if int_6 == "Investigate":
                print("You reverse research and it is revealed that she has stolen images of people's faces")
                print("Later, you find out that Mei is actually a 40 year old African male! You are traumatized and block her. But now you are free and decided to pursue teaching in Romance Scams!")
                print(good_ending)
            elif int_6 == "Trust":
                print("Scam continues... What are you thinking?!")
                section_7()
            elif int_6 == "Confess":
                print("You confess to your family and Yoshioka about your fishy relationship with Mei. Fortunately, your brother, who is an IT company manager helps you out!")
                print("Turns out that Mei is actually a 40 year old African male! You are traumatized and block her. However, your family and Yoshioka are there to comfort you - how sweet!")
                print(neutral_ending)
            elif int_6 == "Keep":
                print("You are in risk of losing your status and money!")
                section_7()

#____________________________________________________________________________________________________________________________________________________________________________________________________________________
                
#create a function for calling out the 7th interaction
def section_7():
    #print the continuation of the story
    print("Mei asks for one last 'investment' to secure your future together. She says it is important!")
    #let the user enter an integer for the question
    int_7 = int(input("""
"How much money will you send to secure our future? "
    """))
    #if the user entered a number equals to or below 0, then end the game and enter the specific ending
    if int_7 <= 0:
      print("You escaped Mei's tricks! Hooray! But there is a problem - you lost quite some money, trust, and love. But you know what? Now you are a cyber-safety advocate!")
      print(mixed_ending)
    #if the user entered a number more than 0 and less than 100, then continue the game using the 8th function
    elif int_7 < 100 and int_7 > 0:
        print("Scam continues, but you begin to suspect Mei... Is she a goldigger?!")
        section_8()
    #if the user entered a number more than or equals to 100 and less than or equals to 999, then continue the game using the 8th function
    elif int_7 >= 100 and int_7 <= 999:
        print("Scam continues and you are monitored by police...")
        section_8()
    #if the user entered a number more than or equals to 1000, then end the game and enter the specific ending
    else:
        print("You lose everything because you are arrested - lose rights, status, money, love, and trust")
        print(bad_ending)

#_____________________________________________________________________________________________________________________________________________________________________________________
        
#create a function for calling out the 8th interaction
def section_8():
    #print the continuation of the story
    print("After, the relationship progresses, and one day, on Valentine's Day (!), an order comes in. It's chocolates and flowers from Mei!")
    #let the user enter a word for the question
    int_8 = input("""
Do you...

"Accept" the gifts, chocolates are the best!
"Deny" them and send them back to Mei
"Give" the present to your neighbor
"Pay" Mei for the gifts? She is a lady, after all
""")
    #if the user entered "Accept", then end the game and enter the specific ending
    if int_8 == "Accept":
        print("You gladly accept them! You eat them all, all 30 bars, because why not? Suddenly, your whole body becomes itchy - you forgot you were allergic to chocolate!!!")
        print("You try to call the ambulance, but you die on the way... Rest In Peace!")
        print("GAME OVER - !Special Ending Unlocked! - you died eating your favourite treat and now enjoy it without any issues - IN HEAVEN!")
    #if the user entered "Deny", then continue the game using the 9th function
    elif int_8 == "Deny":
        print("You deny them because you are a gentleman and suspect that you will have to pay for all 30 bars... You don't have lots of money!")
        section_9()
    #if the user entered "Give", then continue the game using the 9th function
    elif int_8 == "Give":
        print("Instead of gobbling on all the chocolates yourself, you accept them, pay for them (Yikes!) and give them  away, including the flowers, to your neighbor. She is very happy and you begin to share a close, friendship bond with each other")
        section_9()
    #if the user entered "Pay", then continue the game using the 9th function
    elif int_8 == "Pay":
        print("You pay for all of those 30 chocolates! Now, your bank account is completely empty... You are sad and broke! At least you have Mei by your side... right?!")
        section_9()
    else:
        while int_8 != "Accept" and int_8 != "Deny" and int_8 != "Gift" and int_8 != "Pay":        
            print("Your answer does not fit the 4 responses above. Try again!")
            int_8 = input("""
Do you...

"Accept" the gifts, chocolates are the best!
"Deny" them and send them back to Mei
"Give" the present to your neighbor
"Pay" Mei for the gifts? She is a lady, after all
""")
            if int_8 == "Accept":
                print("You gladly accept them! You eat them all, all 30 bars, because why not? Suddenly, your whole body becomes itchy - you forgot you were allergic to chocolate!!!")
                print("You try to call the ambulance, but you die on the way... Rest In Peace!")
                print("GAME OVER - !Special Ending Unlocked! - you died eating your favourite treat and now enjoy it without any issues - IN HEAVEN!")
            elif int_8 == "Deny":
                print("You deny them because you are a gentleman and suspect that you will have to pay for all 30 bars... You don't have lots of money!")
                section_9()
            elif int_8 == "Give":
                print("Instead of gobbling on all the chocolates yourself, you accept them, pay for them (Yikes!) and give them  away, including the flowers, to your neighbor. She is very happy and you begin to share a close, friendship bond with each other")
                section_9()
            elif int_8 == "Pay":
                print("You pay for all of those 30 chocolates! Now, your bank account is completely empty... You are sad and broke! At least you have Mei by your side... right?!")
                section_9()

#___________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________

#create a function for calling out the 9th interaction
def section_9():
    #print the continuation of the story
    print("You have been noticing that Mei is in a rush and not very attentive about your relationship... Suddenly, out of nowhere, Mei confesses to you and wishes to marry you! Wohoo! You feel excited, but you feel something deep down in your guts...")
    #let the user enter a word for the question
    int_9 = input("""
Do you...

"Love" her back and also confess?! You will be with Mei until death does you apart!
"Deny" her feelings and block her? You knew it was a scam all along! 
"Wait" for now and propose to her later?
""")
    #if the user entered "Love", then end the game and enter the specific ending
    if int_9 == "Love":
        print("Ahhh, you - Haruki, and Mei now love each other and want to spend the rest of your lives together. How fortunate! Or is it?..")
        print("Then, Mei asks if she can meet you at your house after safely coming back from overseas. Of course, you agree! However, when it is time to meet her, you step out of your doorstep, and to your surprise...")
        print("You see a male with a gun in their hands. The unknown person says 'Nice meeting you, Haruki, I had a nice time scamming you'.At that moment, you get shot and die while being brought to the hospital...")
        print("GAME OVER - !Special Ending Unlocked! - you died because you thought you were dating Mei, while in real-life it was an African male! How sad...")
    #if the user entered "Deny", then end the game and enter the specific ending
    elif int_9 == "Deny":
        print("You know Mei has been scamming you all along, so you were heartbroken AND poor the entire time! At least now you are a cyber-safety advocate, but still very grumpy...")
        print(mixed_ending)
    #if the user entered "Wait", then end the game and enter the specific ending
    elif int_9 == "Wait":
        print("You were not ready for the sudden confession, which is why you wait 2 weeks to think of a perfect proposal. However, during that period, Mei already blocked you! Then you find out how you have been scammed by an African man all along!")
        print(mixed_ending)
    #if the user does not enter any of these 3 responses, place them in a loop until to enter the appropriate choice
    else:
        while int_8 != "Accept" and int_8 != "Deny" and int_8 != "Gift" and int_8 != "Pay":        
            print("Your answer does not fit the 3 responses above. Try again!")
            int_9 = input("""
Do you...

"Love" her back and also confess?! You will be with Mei until death does you apart!
"Deny" her feelings and block her? You knew it was a scam all along! 
"Wait" for now and propose to her later?
""")
            if int_9 == "Love":
                print("Ahhh, you - Haruki, and Mei now love each other and want to spend the rest of your lives together. How fortunate! Or is it?..")
                print("Then, Mei asks if she can meet you at your house after safely coming back from overseas. Of course, you agree! However, when it is time to meet her, you step out of your doorstep, and to your surprise...")
                print("You see a male with a gun in their hands. The unknown person says 'Nice meeting you, Haruki, I had a nice time scamming you'.At that moment, you get shot and die while being brought to the hospital...")
                print("GAME OVER - !Special Ending Unlocked! - you died because you thought you were dating Mei, while in real-life it was an African male! How sad...")
            elif int_9 == "Deny":
                print("You know Mei has been scamming you all along, so you were heartbroken AND poor the entire time! At least now you are a cyber-safety advocate, but still very grumpy...")
                print(mixed_ending)
            elif int_9 -- "Wait":
                print("You were not ready for the sudden confession, which is why you wait 2 weeks to think of a perfect proposal. However, during that period, Mei already blocked you! Then you find out how you have been scammed by an African man all along!")
                print(mixed_ending)

#________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________
                
section_1()




