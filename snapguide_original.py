import random
Occasions={ 
    "Wedding":
            ["Couple portrait: stand close and look at each other, not the camera",
             "Ring close-up: rest the hands together on a flat, clean surface",
             "First dance: shoot: from a little distance and catch them mid-spin",
             "Family group photo: the tallest people stand at the back, the shortest at the front",
             "Flowers and decor details: get close and shoot from a low angle"],

    "Birthday Party": ["Cake with candles: turn off the big lights so the flames glow",
                       "Blowing out the candles: take the photo just before the breath",
                       "Group photo around the cake: everyone leans in toward the middle",
                       "Opening gifts: catch the surprised face at the moment of unwrapping",
                       "Decorations and balloons: shoot upward to fill the frame with color"],

    "Friends Meetup" : ["Group selfie: hold the phone slightly above eye level",
                         "Candid laughing moment: tell a joke and take the photo while everyone laughs",
                         "Food and drinks on the table: shoot from above, with everything in the frame",
                         "Walking together: walk side by side and photograph from behind",
                         "Funny pose photo: everyone picks a silly pose on the count of three"],
    
    "Travel": ["Famous landmark: stand off to the side instead of dead center",
               "Local food: shoot near a window for natural light",
               "Candid street moment: wait for someone to walk into your frame",
               "Sunset or sunrise: keep the sun at the edge and include a person in silhouette",
               "Selfie with the view: step back so the scenery is clearly visible"],

    "Graduation": ["Cap toss: everyone throws on three and you shoot at the top of the throw",
             "Holding the diploma: hold it at chest height with a proud smile",
             "With family: parents stand close on both sides of the graduate",
             "With friends: arms around each other, all in matching gowns",
             "Walking in the gown: walk slowly toward the camera while looking ahead"],

    "Family gathering": ["Group photo: arrange everyone in a comfortable and natural pose",
                          "Candid moment: capture a spontaneous laugh or conversation",
                          "Sharing a meal: photograph the group enjoying food together",
                          "Playing games: take pictures of everyone engaged in an activity",
                          "Creating memories: focus on the emotional connection between family members"],

   "Portrait": ["Headshot: turn the shoulders slightly and keep the chin a little down",
                "Side profile: look at a point far away and keep the neck relaxed",
                "Laughing candid: think of something funny and don't look at the camera",
                "Full body shot: stand with weight on one leg and one hand in a pocket",
                "Close-up of the eyes: face a window and look straight into the lens"],

}
surprise_ideas = [
    "Shoot from a low angle, looking up at the person",
    "Capture a reflection in a window, mirror or puddle",
    "Photograph hands doing something, like holding or pointing",
    "Use a shadow or silhouette against a bright background",
    "Shoot through a frame, like a door, a window or leaves",
    "Get really close and capture one small detail",
    "Take a photo from behind, so the viewer imagines the face",
    "Ask everyone to jump together and shoot mid-air",
    "Find warm light near a window or at sunset",
    "Try a black and white photo to focus on emotion",
]

def get_occasions():
    number = 1
    for name in Occasions:
        print(number,"-", name)
        number = number + 1
    
def pick_occasion():
    while True:
        choice = input("Please select an occasion by entering the corresponding number: ")
        if choice=="1":
            return "Wedding"    
        elif choice=="2":
            return "Birthday Party"
        elif choice=="3":
            return "Friends Meetup" 
        elif choice=="4":
            return "Travel"
        elif choice=="5":
            return "Graduation"
        elif choice=="6":           
            return "Family gathering"
        elif choice=="7":
            return "Portrait"
             
        else:
            print("Invalid choice. Please try again.")

def show_shots():
    get_occasions()
    choice = pick_occasion()
    print("Shots & Pose Tips for", choice)
    for shots in Occasions[choice]:
        print("-", shots)
    surprise = random.choice(surprise_ideas)
    print("Surprise shot idea for you my dear!:", surprise)

print("Welcome to the SnapGuide!Your pocket photographer.")
print("")
print("SnapGuide helps you take better photos at any event.")
print("Pick an occasion and I will show you:")
print("- 5 shot ideas to capture")
print("- a simple pose tip for each shot")
print("- a surprise idea to try")
print("")
print("Let's get started!")
print("")

while True:
    show_shots()
    again= input("Would you like to see shots for another occasion? (yes/no): ")
    if again=="no":
        print("Thank you for using SnapGuide! Happy shooting!")
        break
    elif again=="yes":
        continue
    print("Invalid input. Please enter 'yes' or 'no'.")

    print("Thank you for using SnapGuide! Happy shooting!")
