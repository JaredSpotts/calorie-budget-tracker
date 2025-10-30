import json
from datetime import *
now = datetime.now()
DATE = now.strftime("%b-%d-%Y %H:%M:%S")
FILE_NAME = "save.JSON"

# Reading from save
def startUP():
    remaining_hours = 24 - (now.hour + (now.minute / 60) )
    
    try:
        in_file = open(FILE_NAME, "r")
        data = json.load(in_file)
        in_file.close()
    except FileNotFoundError:
        print("save.JSON not found")
        return 0, 0, 0, 0, remaining_hours
    
    BMR = data.get("BMR", 0)
    burned_cal = data.get("burned_cal", 0)
    deficit = data.get("deficit", 0)
    consumed_cal = data.get("consumed_cal", 0)
    date = data.get("date", "").split(" ")[0]
    
    #print(date,DATE.split(" ")[0])
    if (date != DATE.split(" ")[0]):
        burned_cal = 0
        consumed_cal = 0
    
    
    #print("Remaining hours:", remaining_hours)
    print("END STARTUP\n\n")
    return BMR, burned_cal, deficit, consumed_cal, remaining_hours


def getUserInput(min_val, max_val):
    while True:
        user_input = input("> ")
        try:
            user_input = int(user_input)
            if user_input < min_val or user_input > max_val:
                raise ArithmeticError
        except ValueError:
            print("Please input an int.\n")
        except ArithmeticError:
            print("Out of Range.\n")
        else:
            return user_input

def getBaseCal(BMR):
    print("Current BMR:", BMR)
    BMR = int(input("New BMR: "))
    return BMR
    
def getBurnedCal(burned_cal):
    print("Burned calories:", burned_cal)
    burned_cal = int(input("New burned calories: "))
    return burned_cal
    
def getDeficit(deficit):
    print("Current calorie deficit:", deficit)
    deficit = int(input("New calorie deficit: "))
    return deficit
    
def getConsumedCal(consumed_cal):
    print("Current consumed calories:", consumed_cal)
    consumed_cal = int(input("New consumed calories: "))
    return consumed_cal
        
def menu(BMR, burned_cal, deficit, consumed_cal, remaining_hours):
    user_input = 0
    while user_input != 5:
        BMR_estimate = int((BMR / 24) * remaining_hours)
        print("Date: " + DATE)
        print("BMR:", BMR)
        print("Burned calories:", burned_cal)
        print("Calorie deficit", deficit)
        print("Consumed calories:", consumed_cal)
        print("BMR estimation for the rest of the day:", BMR_estimate)
        print("Calorie budget:", BMR_estimate + burned_cal - deficit - consumed_cal)
        print("-" * 25, "\n")

        print("Choose an option:\n")
        
        print("[1] - Set BMR")
        print("[2] - Set current calories")
        print("[3] - Set calorie deficit")
        print("[4] - Set consumed calories")
        print("[5] - Exit")
        
        user_input = getUserInput(min_val = 1, max_val = 5)
        
        print()
        if(user_input == 1):
            BMR = getBaseCal(BMR)
        elif(user_input == 2):
            burned_cal = getBurnedCal(burned_cal)
        elif(user_input == 3):
            deficit = getDeficit(deficit)
        elif(user_input == 4):
            consumed_cal = getConsumedCal(consumed_cal)
        
    
    return BMR, burned_cal, deficit, consumed_cal

def writeData(BMR, burned_cal, deficit, consumed_cal):
    data = {
        "BMR": BMR,
        "burned_cal": burned_cal,
        "deficit": deficit,
        "consumed_cal": consumed_cal,
        "date": DATE
    }
    out_file = open(FILE_NAME, "w")
    json.dump(data, out_file)
    out_file.close()
    print("save.JSON written")

def main():
    BMR, burned_cal, deficit, consumed_cal, remaining_hours = startUP()
    BMR, burned_cal, deficit, consumed_cal = menu(BMR, burned_cal, deficit, consumed_cal, remaining_hours)
    writeData(BMR, burned_cal, deficit, consumed_cal)
    
    
main()