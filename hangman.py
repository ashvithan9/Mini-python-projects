import random


# list of words that can be used in hangman
word_list = [
    "python",
    "galaxy",
    "whisper",
    "horizon",
    "nebula",
    "puzzle",
    "crystal",
    "jungle",
    "compass",
    "island",
    "lantern",
    "saffron",
    "thunder",
    "harbor",
    "ember",
    "cascade",
    "voyage",
    "harvest",
    "quartz",
    "voyager",
    "shadow",
    "falcon",
    "riddle",
    "planet",
    "fortune",
    "mystic",
    "miracle",
    "engine",
    "blossom",
    "orbit"  ,
    "abyss",
    "cryptic",
    "phantom",
    "zephyr",
    "vortex",
    "labyrinth",
    "alchemy",
    "eclipse",
    "nebula",
    "mirage",
    "paradox",
    "quartz",
    "harpoon",
    "serpent",
    "cascade",
    "chimera",
    "tundra",
    "ember",
    "specter",
    "onyx",
    "harvest",
    "nomadic",
    "glacier",
    "harbinger",
    "zenith",
    "talisman",
    "maelstrom",
    "solstice",
    "obsidian",
    "sentinel" ,
     "quiver", "fjord", "glyph", "knoll", "banquet", "chimney", "zealous",
    "opaque", "spectrum", "fragment", "harvested", "junction", "lexicon",
    "pinnacle", "quiver", "ravager", "silhouette", "typhoon", "undertow",
    "vagabond", "warlock", "yonder", "zephyrion", "calamity", "dwindle",
    "fathom", "hinterland", "insomnia", "javelin", "keystone", "luminary",
    "marigold", "nectar", "omen", "pendulum", "quasar", "rapture", "saffron",
    "tapestry", "umbrage", "vintage", "waterfall", "yearling", "zircon",
    "citadel", "basilisk", "dormant", "ferocity", "garnet", "horizon",
    "illuminate", "jargon", "kindred", "labyrinthine", "mosaic", "nirvana",
    "obsidianite", "pavilion", "quell", "runestone", "synthesis", "trellis",
    "utopia", "vigilant", "wanderlust", "yokel", "zodiac", "borealis",
    "cobalt", "draconic", "effigy", "fissure", "granite", "halcyon",
    "incense", "jubilee", "kinetic", "levitate", "mariner", "nebulous",
    "opacity", "plummet", "quilted", "resonance", "torrential", "untamed",
    "verdure", "willow", "xenolith", "yearn", "zealotry"
]

stages_asci_art=['''
                   +-----+
                   |     |
                   |     O
                   |    /|\\
                   |    / \\
                   |
                ===========
                Lives: 🤍 🤍 🤍 🤍 🤍 🤍
                GAME OVER

                 
                
                ''',
                '''
                  +-----+
                  |     |
                  |     O
                  |    /|\\
                  |    / 
                  |
                ===========
                Lives: ❤️ 🤍 🤍 🤍 🤍 🤍

                
                ''' ,
                '''
                  +-----+
                  |     |
                  |     O
                  |    /|\\
                  |    
                  |
                ===========
                Lives: ❤️ ❤️ 🤍 🤍 🤍 🤍

                ''' ,
                '''
                  +-----+
                  |     |
                  |     O
                  |    /|
                  |    
                  |
                ===========
                Lives: ❤️ ❤️ ❤️ 🤍 🤍 🤍

                ''',
                '''
                  +-----+
                  |     |
                  |     O
                  |     |
                  |    
                  |
                ===========
                Lives: ❤️ ❤️ ❤️ ❤️ 🤍 🤍

                ''',
                '''
                  +-----+
                  |     |
                  |     O
                  |    
                  |    
                  |
                ===========
                Lives: ❤️ ❤️ ❤️ ❤️ ❤️ 🤍

                ''',
                '''
                  +-----+
                  |     |
                  |     
                  |    
                  |    
                  |
                ===========
                Lives: ❤️ ❤️ ❤️ ❤️ ❤️ ❤️

                '''
                
 

]

print('''
        ██╗  ██╗ █████╗ ███╗   ██╗ ██████╗  ███╗   ███╗ █████╗ ███╗   ██╗
        ██║  ██║██╔══██╗████╗  ██║██╔════╝  ████╗ ████║██╔══██╗████╗  ██║
        ███████║███████║██╔██╗ ██║██║  ███╗ ██╔████╔██║███████║██╔██╗ ██║
        ██╔══██║██╔══██║██║╚██╗██║██║   ██║ ██║╚██╔╝██║██╔══██║██║╚██╗██║
        ██║  ██║██║  ██║██║ ╚████║╚██████╔╝ ██║ ╚═╝ ██║██║  ██║██║ ╚████║
        ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝  ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝

      ''')

chosen_word =random.choice(word_list)
letter_figuring_out_list=[]
placeholder=""

for i in range (0,len(chosen_word)):
    placeholder+="-"
    


   
print("------ Welcome to the hangman game! ------ ")


    
print()
print(placeholder)
print()






user_letter=""

game_over=False
correct_letters=[]

lives=6




while not game_over:
    print()
    user_letter=input("Enter the letter that might be in the list ?\n").lower()

    print("The letter you choose: "+user_letter)
    display=""
    
    if user_letter in correct_letters:
        print(f"You have already guessed {user_letter}")
    

    
    for letter in chosen_word:
        
            
        if user_letter==letter:
            display+=letter
            correct_letters.append(letter)
            
        elif letter in correct_letters:
            display+=letter 
            
                    
        else:
            display+="_"
            
        
            
    if user_letter not in chosen_word:
        lives-=1
        print(f"Your guessed {user_letter}, that's not in the word. You loose. ")
        if lives<=0:
            print (f"You Loose! The correct word is {chosen_word} ")
            game_over=True
              
            

    
            
            
    print()
    print(display)
    print()
    print(f"You have {lives} lives left")
    if display==chosen_word:
        game_over=True
        print("You win!")
        break
        
    print(stages_asci_art[lives])
    

    






