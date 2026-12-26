init:
    define ml = Character(_('Stamatios'), color="#4d5979")
    define f = Character(_('[name]'), color="#7785aa")
    define g = Character(_('Aglaia'), color ="#8bbfd3")
    define r = Character(_('News Reporter'), color="#9fc5e8")
    define t = Character(_('Akakios and friends'), color="#5395d2")
    define ch = Character(_('Chmonya'), color="#7785aa")

transform jump:
    xalign 0.5 yalign -1
    linear 0.1 yalign 0.5

label start:

    stop music
    scene black
    "The game contains descriptions and subtle visual depictions of stalking, murdering, kidnapping, child abuse and more. Are you willing to proceed with the story?"
    
    menu:
        "Yes":
            $ overaged = True
        "No":
            return

    $ name = renpy.input("What's your name?")
    if name == "":
        $ name = ch
 
    play sound "boing.mp3"
    "..."
    play sound "boing.mp3"
    "..."
    "Alarm's off. {w}6:30 AM."
    f "Another day, another {bt}slay{/bt}."
    "Turning off the alarm clock, I stand up to get started with the day - bathroom, breakfast, dressing up."
    "Once done, I leave my fortress to get. {w=0.5}That. {w=0.2}BACHELOURS." 
    "To gain a lot of money, become a professional in the field and all the jazz."
    "... {w}Hopefully?"

    scene uni_l
    with fade
    play music "standart.mp3" loop

    "I don't particularly have a lot of friends from university. Just some acquaintances we discuss homework and recent news with."
    "Which is why obtaining someone closer after getting piss drunk in the dormitory and making fun of myself was more than surprising."
    show a_grin
    with move
    g "Howdy, [name]. How you doinnn'?"
    "I felt a tap on my shoulder and saw a dashing smile aimed at me."
    f "Good morning! Still waking up, haha. You?"
    g "O{w=0.5}M{w=0.5}G"
    g "Same. {w}Though I {i}do{/i} have an offer you {i}can't{/i} reject."
    g "Like, obviously."
    show a_smile
    g "We're having a board game hangout tonight." 
    g "We'll have some booze and, surprise, board games." 
    g "I'll introduce you to everyone so don't be shyy."
    "I took only a few moments of thinking before replying like a true human being unworthy of becoming a waifu."
    f "Uhm{w=0.5}, i-if Aglaia says so..." 
    f "I wouldn't mind attending{w=0.7}, perhaps after my shift..."
    hide a_smile
    show a_grin
    g "Now, it's too early in the morning for the flirting."
    g "I'll text you the dorm room's number, come when you're free from your penal servitude in that cinema."
    hide a_grin
    with moveoutright
    "We joked around a bit and then said our goodbyes, heading to our campuses since the lectures were about to start."
    "And after gruesome hours of listening and taking notes? Gruesome hours at my part-time job that keeps my bills paid and provides me an okay amount of food."

#PERFECT SO FAR

    scene locker
    with fade

    "Arriving at the cinema, I changed into the assigned black uniform, already making my way to the broom as I was told to help with the cleaning in one of the Five Nights at Frederick's themed hall."
    show s_w_shadow
    with dissolve
    "Once in the storage room I was greeted with a very familiar back, the person seemingly having not noticed me yet."
    "So, without much hesitation, I poke into the figure's side, letting out a half-hearted yelp as I watched their reaction."
    show s_w_frown
    with vpunch
    ml "!" 
    ml "Dadgum"
    "The figure jumped with a quiet hic, turning around immediately and raising a judging eyebrow before recognizing me."
    show s_w_mischevous
    ml "{i}You{/i}. {w}I could have called you a swear word but wouldn't since I'm a {bt}nice guy{/bt}."
    "He flashes a grin. Someone is in a good mood today."
    f "Hello, Stamatios. Thank you for being such a nice guy then."
    show s_w_smile
    ml "You're very welcome."
    "Stamatios is... quirky{w=0.5}, so to say."
    "At first he wouldn't even acknowledge my hello's and would barely glance at me."
    "But, somehow, the more shifts we got, the more he began opening up to me." 
    "And right now I would even call him my best buddy, spending time outside the working hours and stuff. The irony."
    ml "Let me guess, you were told to clean the Frederick's hall?"
    ml "Almost all of the cinema forces were sent there to get rid of kids' mess."
    f "You're exaggerating. But yes."
    ml "I'll join you."
    "He added almost casually, as if it was simply logical to get to work together."
    "Which it must be at this point."
    f "Perfect. I'll gladly slack off while watching you earn your wages."

#PERFECT SO FAR

    scene fnaf
    with dissolve
    play music "odd.mp3" fadeout 1 fadein 1

    "As we started picking all the litter, the conversation flew easily, talking about our day, studies, cat memes."
    f "Oh, by the way. I got invited to a board game night by Aglaia tonight." 
    f "Do you remember her? That's so cool, I'm actually excited!"
    show s_w_blank
    "Stamatios's eyes immediately flickered to me at the news."
    "He was oddly silent for a long moment, simply staring at me."
    hide s_w_blank
    show s_w_unamused
    ml "Oh, wow. Good for you."
    ml "Don't you have board games at home though?"
    f "{w=0.5}What do you mean?"
    f "I do have games at home but I don't host a party. I'm coming for people, not for the board games."
    "Stamatios listened closely to my explanation before nodding once, returning back to work before asking another sudden question."
    hide s_w_unamused
    show s_w_annoyed
    ml "Since when are you an extravert? {w=0.2}Thought you were in your losercore era like me."
    f "I mean, kind of. But it sounds fun, especially since I get to spend some time with Aglaia."
    hide s_w_annoyed
    show s_w_blank
    pause(1.0)
    stop music
    ml "Y̜͍̟͓̝͍̼͌ͥͭ̎ͨ̊͂ͯͯͫ̌̒ͬ̊͘̚̕_̋ͣ̔ͭoṵ̵̧̤͕̱̟̪̯̜ͮ͗ͨ̉̇ͦͫ d̸̶͖̪̮̈͑ͬͩ̈́ͅǫ̵̷̡̧̛͙͍̣̫̠̞͕̣͕ͥͧ̑̿ͭ͑̋͑ͮ̑͐ͬ̓ͨ͌͑̕͘͟͜͢͡͝͝ͅn'̸̵̰̣̥̱̥͎̯̥͕͇̺̝̲͔̩̅͊͛͌͒ͭͪ̋̎̾͗̃̕͝͠͞ͅt̵̛͍̼̳̑̏̆ͤ͜ nͬe̵̛͚͇̬̪̖̟̝͖̯̤̲͉̽ͩ̑̒̾̀͊ͧ́̑̂ͨ̐̉̃̅̚͘̕͞ͅͅͅe̢̫͔̪̳̱͚̞̻̝͖̻ͬ̇͒̃ͪ͑̏̌ͫ̇̊̿̅̎͊ͮ̓̑́̄͐̊̋ͩ͌͊ͣͪ͟͢͞ḑ̡̮̰̮̝ͦͯ a̛͍͉̪̝̍̉̄n̳̰͎͕̼̼̳͕̂̂ͦ̌̿̓ͧͪ́̆͒͘͜ÿ̵̡̗̰̭̦̮̫̺̮̙̭͕̮̳̬͂ͧ̆͒̃̓̃ͪ̏͋ͭ́̔̅́̑̅ͧ̚͝_͕̠ͫ̔̉̽on̙̫ͣ̔͐_̪̩̤͎̗͙ͭͯ̑̓̂̑ͫ̄ê͔ͪ̎ͮ̋̽́ͫͭ̋͠ b̛̞̭̖̜̦̣͖ͭ́̈̈͗̓͆͢u͛̂̌͗t̛̟̖̫͇͇͖̪̟̤̱̝̟͕͍ͥͫ̋͆̍̉̈́̈ͦͮͪ̎̽ͨ̃̐̃ͥ͊͛ͨ̕͢͝͡ m͚͙͈͈̔̓͒̾ͣ͐ͅe̯{nw}"
    f "Huh?"
    ml "Nothing."

    hide s_w_blank
    with moveoutleft

    "We finished cleaning the hall without saying a word."
    "The air got awkward and I wasn't sure how to diffuse it, considering how I've never seen Stamatios act so weird."
    "Then we parted, having been assigned different tasks. {w}Thank you, Mr. Manager Sir."

#PERFECT SO FAR

    scene locker
    with dissolve

    "After changing into my casual clothes in the locker room as the shift ended, I checked the bus schedule and plugged in my earphones.{nw}"

    show s_l_neutral at Move((0.5, 2.0), (0.5, 0.5), 0.2, xanchor=0.5, yanchor=0.475)

    ml "Wait."
    f "Thank you for the heart attack."
    ml "Listen. {w=0.3}Don't go to that party night."
    play music "lower.mp3" loop
    hide s_l_neutral
    show s_l_sardonic
    ml "Stay with me instead, I can show you my studio flat." 
    ml "We can play the board games. {w}Just{w=0.2}{nw}" 
    ml "don't go with Aglaia{w=0.5}, please."

menu:
    "I'll join you":
        jump you
    "I'll join Aglaia":
        jump aglaia
    "I won't join anyone":
        jump anyone

label you:
    hide s_l_sardonic
    show s_l_grin
    ml "I knew I could trust you!"
    "He smiled, so warmly and widely. Almost like these words meant the world to him."
    hide s_l_grin
    show s_l_smile
    ml "Then it's settled. {w=0.2}You can return back home, take a rest and collect all the board games you'd want to play."
    ml "Text me once you're ready, I'll send you the address."
    hide s_l_smile
    with moveoutleft
    stop music fadeout 2.0
    "And with that Stamatios was gone, leaving me alone and baffled."
    "Wouldn't it be more convenient to play the board games at my place then? {w=0.2}Whatever."

    scene black
    with dissolve

    "I didn't take too long in my dorm room, picking regular playing cards and Duo."
    "A perfect choice."
    "Soon after Stamatios send the address and I got off."

    scene blok
    with fade

    "Arriving to his apartment complex I dialed the front door's code."
    "Walking up to his flat I spotted Stamatios standing at the doorway with an index finger by his lips." 
    "Were the walls really {i}that{/i} thin in here that I had to stay quiet?"
    "I nodded, stepping over the threshold as the door clicked shut behind us with finality."

    scene black
    with dissolve

    play music "lowest.mp3"

    "The first thing I saw was... {w=0.5}nothing. Total darkness."
    show s_d_sardonic
    ml "So, uhm. {w=0.2}I'm a bit weird when it comes to living, basically."
    ml "Don't judge me please."
    "He sounded a bit bashful as he turned on the torch on his phone, some-what illuminating the hallway."
    ml "I don't really like turning on the lights, gets me a bit overwhelmed."
    ml "So I use the phone's torch when needed, in the mornings and noons sunlight is enough for me."
    hide s_d_sardonic
    show s_d_smile
    ml "Bathroom's there, kitchen's over there."
    ml "Living room {i}slash{/i} bedroom is in here."
    hide s_d_smile
    show s_d_mischevous
    ml "How about I show you something {i}you{/i} are curious about?"
    ml "What interests you the most?"

    $ choices = [1, 2, 3]
    menu loop:
        "Closet down the hallway" if 1 in choices:
            stop music
            hide s_d_mischevous
            show s_d_blank
            pause(1)
            ml "That's... {w=0.2}oddly specific. Guess it piqued your attention, huh?"
            "Despite looking a bit confused and reluctant he led me to the closet."
            hide s_d_blank
            with dissolve
            "Just as he was about to open it, he wrapped an arm around around my shoulders firmly."
            "I couldn't pull away even for a bit."
            ml "Look closely. Don't forget any detail."
            scene closet
            play music "creepy.wav"
            pause(1.5)
            "... I saw myself. The pictures, the sewed toys."
            "Hairpins I lost months ago. Even a spoon I used???"
            "Each and every thing was dated. I was at a loss for words."
            show s_d_blank
            ml "Can you imagine? I paid attention to every single thing."
            ml "As long as it was about you."
            hide s_d_blank
            show s_d_unamused
            ml "Before we met I would have never imagined I could become so romantic."
            ml "Be honest, are you a witch? Not that it matters, haha. Wouldn't want falling out of love with you."
            hide s_d_unamused
            show s_d_wild
            ml "I love you, [name]. Lloovvee you."
            ml "Love you. {i}Love you{/i}. {bt}Love you.{/bt}"
            ml "Totally in love with you."
            ml "Could you say... {w=0.5}this is reciprocated?"
            menu:
                "No way":
                    pause(0.5)
                    ml "Is that your final decision?"
                    menu:
                        "I hate you":
                            jump ihateyou
                    
                        "Sorry, mis click. I love you":
                            jump iloveyou
                    
                "Absolutely":
                    jump iloveyou

        "Balcony" if 2 in choices:
            jump balcony
        "Kitchen" if 3 in choices:
            show s_d_grin
            ml "But it's just a kitchen! Nothing special in there."
            ml "Cleaned it while I was waiting for you."
            hide s_d_grin
            $ choices.remove(3)
            jump loop

label aglaia:
    stop music
    hide s_l_sardonic
    show s_l_frown
    ml "..."
    ml "I understand. You don't want to lose your {i}one and only friend{/i}."
    ml "Because you have {i}no one else besides her{/i}."
    hide s_l_frown
    with moveoutleft
    "Stamatios stormed off, not letting me to explain myself."
    "I sighed, wondering what to do now."
    "He totally took the rejection personally."
    scene cinema
    with fade
    show s_o_blank
    with dissolve
    "Just I left the building I luckily found Stamatios standing by the back entance."
    f "Hey!"
    "I grabbed him by the hand, silently asking to stay and hear me out."
    f "I'm sorry for hurting you. Just choosing her for a party night once doesn't mean I'm leaving behind our friendship. I still appreciate what we have and would hate it go break over something so minute."
    hide s_o_blank
    show s_o_annoyed
    ml "Minute?"
    menu:
        ml "[name], tell me. If you were to have a drink, would you choose water or wine?"
        "Water":
            ml "Why?"
            f "I don't drink alcohol."
            ml "You're impossible."
            hide s_o_annoyed
            show s_o_blank
            "After a moment of silence he spoke in a less frustrated tone."
            ml "See you next shift, I suppose."
            f "Yeah. Hope you'll have a great night."
            "He tugged his hand away, leaving first and ending this conversation."
            hide s_o_blank
            with moveoutleft

            scene black with dissolve
            "..."
            "I have never seen Stamatios ever again since that day."
            "I didn't know his address, his friends nor the relatives. He seemed to have blocked my number, too."
            "I hope he didn't overthink it."
            pause(0.2)

            "ENDING 4 - He let go."

            return

        "Wine":
            hide s_o_annoyed
            show s_o_frown
            ml "I knew it."
            ml "You love the taste. Just like everyone else."
            ml "Even if it has no benefit for your miserable body."
            "He seemed even more annoyed by my answer, storming off without glancing back."
            hide s_o_frown
            with moveoutleft
            "I left him be, deciding to have a conversation once he's cooled down and I'm able to find the right words quickly."
            scene black
            with dissolve
            "Getting back to the dorms I brought two plastic bags of leftover popcorn from the cinema, everyone seemed ecstatic about it."
            "I enjoyed my night with Aglaia, having met new people due to her."
            scene uni_d
            with dissolve
            "Feeling a bit dizzy from drinking I decided to have a breather, stepping out into the chilly November air, looking up at the moon."
            "After a few moments of silence I heard some rustling in the alley just behind the corner."
            play music "gul.mp3" loop
            "I took a peak, curious to figure out the source of the noise."
            show s_w_shadow
            with dissolve
            "The moment I spot a dark figure looming in the shadows I got yanked in, experiencing an impossible pain in my abdomen."
            scene black
            with hpunch
            "Just as I was about to scream the figure squeezed my throat with the free hand, cutting out both the oxigen and an attempt to make noise."
            "The pain only kept adding on, up until I could't see nor feel anything."
            pause(0.2)
            "..."
            r "...James. Yesterday night at 3:16 AM a young woman's body was found by the university's campus with over 12 knife wounds in her abdomen and chest area."
            r "Witnesses are currently being questioned by the detectives while the police is searching the area for the clues."
            r "No official message came from the univer-..."
            pause(0.2)

            "ENDING 5 - He wasted his gentle devotion on someone like you."
            
            return

label anyone:
    f "If it really matters so much to you, I won't join. But your reaction killed the mood for any fun if I'm being honest."
    f "Sorry. {w}Maybe next time?"
    hide s_l_sardonic
    show s_l_neutral
    ml "Could you visit my flat either way? Not for the games, there's something I want to show you."
    f "... sure."
    stop music fadeout 1.5
    scene black
    with dissolve
    "I followed Stamatios out of the cinema to his apartment complex."
    "The air was even more tense now, none of us trying to ease it."
    "As we approached, I paid attention to the building and how shabby it looked."
    "The rusty front door, a panel for dialing code looked like it was torn out of its socket more than it should. So quiet it felt like no neighbors were inside."
    "No wonder Stamatios had always been reluctant to show me his place."
    "Once inside, he led me towards his flat, locking the door behind us once we were over the threshold."
    play music "lowest.mp3"
    show s_d_unamused
    ml "You know, [name]. I've been thinking about it for a long time, about all the words I want to tell you and don't know how."
    "His voice sounded almost menacing. I could feel his eyes on me despite the darkness around us."
    ml "Because I don't want you to leave. Ever."
    ml "I want us to stay together. To chat, to joke, to enjoy ourselves. Sounds almost too good to be true, right?"
    hide s_d_unamused
    with dissolve
    "He forced me down on the chair, most probably by the kitchen table."
    "He flicked on the kitchen lights, blinding me for a moment due to how bright they were."
    stop music
    scene kitchen
    pause(2)
    play music "creepy.wav" fadein 1
    ml "So I'll ask. Do you want to play board games with me?"

    menu:
        "Yes":
            show s_l_grin
            ml "{bt}Purr-fect!{/bt}"
            ml "You just needed some convicing. {w}You're so silly and lovely."
            "Stamatios's mood lifted instantly, smiling at me warmly and innocently."
            ml "Now, let's start with Oligopoly, shall we? I have a limited edition. {w}Guess which one."
            ml "Of course it's Tiki Tiki Phonk Club! I was worshipping these girls back when they were still on top."
            scene end_6
            with dissolve
            "And so we played the board games together with Stamatios at the kitchen table until I was drifting off, loosing all my hotels on Sayonari street."
            scene black
            with dissolve
            "He tucked me to sleep in his living room, having messaged our Mr. Manager Sir I'll be off for a week due to an illness."
            "What happens after this week?"
            "Don't want to think about it."
            pause(0.2)

            "ENDING 6 - Board game night with your best friend!"

            return

        "No":
            ml "..."
            show s_l_wild
            ml "Well. {w}Not that you know what's best for you either way!"
            scene black
            with hpunch
            "In a moment Stamatios reached out, yanking me firmly by the arms and dropping down on the floor."
            f "Oof."
            "He settled down on my back, locking my wrists in handcuffs."
            $ time = 1.0
            $ timer_range = 1.0
            $ timer_jump = 'scream'
            show screen countdown
            menu:
                "Struggle":
                    stop music
                    hide screen countdown
                    show s_l_crazed
                    ml "Boing!{nw}"
                    play sound "boing.mp3"
                    hide s_l_crazed
                    "..."
                    "..."
                    scene end_7
                    with dissolve
                    "... I slowly open my eyes, feeling the throbbing pain in my head."
                    "The whole body was aching as I looked around, trying to figure out what's going on."
                    "My eyes settle on the TV set right before me."
                    "I do my best to focus on the voices speaking and images flashing."
                    r "...James. Yesterday night at 3:16 AM a young woman's body was found by the university's campus with over 12 knife wounds in her abdomen and chest area."
                    r "Witnesses are currently being questioned by the detectives while the police is searching the area for the clues."
                    r "No official message came from the univer-..."
                    ml "[name]! You awake?"
                    show s_l_grin
                    ml "I made us a snack. Oat pancakes with Greek yoghurt, your favorite."
                    ml "Oh{w=0.2}, and don't worry about the cinema. I wrote a resignation paper for you, already submitted."
                    ml "Sit up, I'll feed you if you want, {bt}lllovely{/bt}."
                    hide s_l_grin
                    with dissolve
                    pause(0.2)

                    "ENDING 7 - He knows my favorite dish?"

                    return

                "Stay still":
                    stop music
                    hide screen countdown
                    f "Stamatios."
                    ml "Don't."
                    f "Listen. I'll- {w=0.5}I'll do anything. Just don't kill Aglaia, please."
                    ml "...{w} anything?"
                    ml "I've been having a...{w=0.2} fantasy."
                    ml "About you."
                    ml "But you'd never agree to fulfill it. Unless threatened, I assume."
                    ml "I want you to ..."

                    scene end_8
                    with fade
                    play music "gul.mp3" loop

                    "We were sitting by the dining table, both looking at the plush toys before us along with the tea cups, looking neat and cute."
                    t "Daddy, this is the best tea party I've ever had! [name] joined us too!"
                    t "I knew [name] loved us and would never {i}dump us{/i}."
                    ml "Of course you're loved, Akakios. Children are {i}never{/i} meant to be tossed aside by their parents."
                    ml "No such thing should ever happen!"
                    ml "Right, darling?"

                    "ENDING 8 - Tea time with your new family <3"

                    return



label ihateyou:
    stop music
    ml "..."
    hide s_d_wild
    show s_d_crazed
    ml "Wrong answer!{nw}"
    play sound "boing.mp3"
    scene black
    hide s_d_crazed
    pause(3.0)
    "... head hurts like hell as I slowly open my eyes."
    scene end_1
    with dissolve
    "Looking around was so painful. The last thing I remember was a heavy thud of a metallic pipe."
    "Against my head, I assume."
    "Sitting up the bed, I- {w=0.2}... the bed?"
    "Oh, I'm on an air mattress instead."
    "... {w=0.5}with a coff-{nw}"
    show s_l_unamused
    with moveinleft
    ml "Finally awake? Good."
    ml "Was starting to get worried, lol."
    hide s_l_unamused
    show s_l_blank
    ml "Glad to see you're too timid to open the coffin yourself."
    hide s_l_blank
    show s_l_frown
    ml "But not timid enough to say you {i}hate me{/i}, apparently."
    hide s_l_frown
    show s_l_neutral
    ml "Anyway, the autumn is ending. {w=0.2}And the balcony has no heater."
    ml "How about you start liking me before the temperature drops?"
    ml "We're on the seventh floor, don't even consider jumping out of the window to escape."
    ml "Balcony's lock is pretty much unpickable with how little tools you have in here."
    ml "You never know when the ghosts raise awake to hunt you down too."
    hide s_l_neutral
    show s_l_unamused
    ml "I'm sure you'll figure your feelings out. Don't be dumb."
    hide s_l_unamused
    with moveoutleft
    pause(0.2)

    "ENDING 1 - The winter is coming, fall in love fast."

    return

label iloveyou:
    hide s_d_wild
    show s_d_grin
    ml "A pretty little thing. I fell in love with you all over again."
    "He pulled me in a soft, reverent kiss. I couldn't help but reciprocate it."
    "Breaking it, Stamatios pressed his forehead against mine, looking unbearably warm and loving."
    ml "Thank you. You made me the happiest man alive."
    ml "Should we hang all your pictures around the room then? {w=0.2}You look lovely on them after all."
    hide s_d_grin
    with dissolve

    scene end_2
    with dissolve
    "As we hanged the pictures, Stamatios explained how he got each and every one."
    "Some of them were selfies he initiated, others - totally creepy stalkerish ones."
    "But I didn't mind that. Because that's what true love is."
    pause(0.2)

    "ENDING 2 - He said I look pretty when hanging on a wall."

    return

label balcony:
    hide s_d_mischevous
    show s_d_blank
    ml "Balcony. The place that's usually stuffed with all the useless rubbish."
    ml "You really want to see that?"
    "..."
    ml "Guess I'll... {w=0.5}just show you."
    hide s_d_blank 
    with dissolve

    scene balcony_d_closed
    with dissolve
    "The balcony was pretty neat despite his description."
    "The only thing in here was a giant wooden box, standing there and looking odd."
    ml "That's a coffin."
    ml "My father's coffin. {w=0.5}Stands in here for a while now."
    "He slowly pulls the lid open, revealing the mere remnants of bones."
    scene balcony_d_open
    with dissolve
    pause(1.5)
    show s_d_annoyed
    ml "He died early, thankfully. Got to live with him for only 5 years before my adoptive family took me in."
    ml "Mother couldn't care less about me."
    ml "..."
    ml "He wasn't... {w=0.2}a good parent. Always hitting me, calling names."
    ml "I have a lot of scars left from him."
    ml "He used to pick the cigarette buds against my skin."
    ml "The louder I cried, the more he hit."
    ml "The less I cried, the more violent he would become."
    ml "There has never been a right answer."
    hide s_d_annoyed
    show s_d_sardonic
    ml "Surprisingly I grew up sane. Usually people like me become maniacs or something."
    ml "Ended up digging his grave for the coffin though. Was feeling strangely nostalgic at some point."
    ml "Decided that returning it back to the dirt was too much of a hassle."
    ml "Don't mind it staying in here. {w=0.5}Even if his ghost hunts me sometimes."

    menu:
        "I'm leaving":
            hide s_d_sardonic
            show s_d_wild
            jump ihateyou
        "It's okay":
            f "I'm so sorry to hear that."
            f "Total scumbags, both your mother and father."
            ml "Cruel."
            ml "But I must be even more cruel since your words make me happy."
            f "That makes both of us then."
            hide s_d_sardonic
            show s_d_smile
            "We smiled at each other, not saying a word for some time as we watched the coffin and bones in it that carry no significant meaning anymore."
            ml "Should we do something with what's left of him?"
            f "We can burn him down."
            hide s_d_smile
            show s_d_grin
            ml "Only if you're leading the mission."
            hide s_d_grin
            with dissolve
            play music "gul.mp3" fadeout 1 fadein 1
            "The same night we put the remnants into the plastic ThreeSixteen bag, carrying them out along with the gasoline and the lighter."
            scene end_3
            with fade
            "Once in a nearby forest we made a small clearing, setting the small fire and tossing Stamatios's father in it."
            "As the bones cracked occasionally we decided to burn some marshmallows, not wasting an illegal fireplace."
            "And they said romance is dead nowadays."
            pause(0.2)

            "ENDING 3 - Never tasted marshmallows this good!"

            return

label scream:
    stop music
    show jump
    play music "jump.mp3"
    $ renpy.pause(6.0, hard=True)
return
