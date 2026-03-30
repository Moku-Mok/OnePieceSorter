import json, operator

filename = "goats_data.json"

def choices():
    print("O N E  P I E C E  G O A T S")
    print("Episode Rating System")
    print("")
    print("(1) View Goats")
    print("(2) Edit Goats")
    print("(3) Sort Viewer")
    print("(4) Exit")

def view_data():
    with open (filename, "r") as f:
        temp = json.load(f)

        for entry in temp:
            ep = entry["episode"]
            rating = entry["rating"]
            goat = entry["goat"]

            print(f"Episode : {ep}")
            print(f"Rating  : {rating}")
            print(f"Goat    : {goat}\n")


def write_data():
    item_data = {}
    with open (filename, "r") as f:
        temp = json.load(f)
    item_data["episode"] = input("Episode Number: ")
    item_data["rating"] = input("Episode Rating: ")
    item_data["goat"] = input("Episode Goat: ")
    temp.append(item_data)

    with open (filename, "w") as f:
        json.dump(temp, f, indent=4)

def sort_data():    
    print("")
    print("Episode Sorting")
    print("")
    print("(1) Sort by Goats")
    print("(2) Sort by Ratings")
    print("(3) Sort by Episode Number")
    
    
    sort_choice = input("\nEnter Number: ")

    with open (filename, "r") as f:
        temp = json.load(f)

        ratingList = []

        for thing in temp:
            if thing["episode"] not in ratingList and thing["episode"] != "episode":
                ratingList.append(dict(episode = int(thing["episode"]), rating = float(thing["rating"])))



        if sort_choice == "1":
            goatList = {}

            for thing in temp:
                if thing["goat"] not in goatList :
                    goatList.update({thing["goat"]:1})
                else:
                    goatList[thing["goat"]] += 1
        
            sortedGoatList = sorted(goatList.items(), key=operator.itemgetter(1), reverse=True)
            #print(sortedGoatList)
            for k, v in sortedGoatList:
                print(f"\nGoat: {k}")
                print(f"Times Goated: {v}")

        elif sort_choice == "2":
            #print(sorted(ratingList, key=operator.itemgetter("rating"), reverse=True))
            for thing in sorted(ratingList, key=operator.itemgetter("rating"), reverse=True):
                print(f"\nEpisode: {thing['episode']}")
                print(f"Rating: {thing['rating']}")


        elif sort_choice == "3":
            #print(sorted(ratingList, key=operator.itemgetter("episode"), reverse=True))
            for thing in sorted(ratingList, key=operator.itemgetter("episode"), reverse=True):
                print(f"\nEpisode: {thing['episode']}")
                print(f"Rating: {thing['rating']}")

        
        print("\n")



    


while True:
    choices()
    choice = input("\nEnter Number: ")

    if choice == "1":
        view_data()
    elif choice == "2":
        write_data()
    elif choice == "3":
        sort_data()
    elif choice == "4":
        break
    else:
        print("Not a valid choice.")
