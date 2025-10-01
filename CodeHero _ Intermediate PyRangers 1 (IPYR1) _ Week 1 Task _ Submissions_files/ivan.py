import matplotlib.pyplot as plt
import pandas as pd

def Emotion():
    dates = []
    moods = []
    mood_cart = {"sad": 1, "neutral": 2, "happy": 3}

    print("Moods: Sad = 1, Neutral = 2, Happy = 3")

    for i in range(3):  
        
        date = int(input("Enter the date: "))
        mood = input("Enter your mood: ")
            
        if mood in mood_cart:
            dates.append(date)
            moods.append(mood_cart[mood])


    plt.pie(dates, moods, color="b", marker="o", linestyle="-")
    plt.xlabel("Date")
    plt.ylabel("Mood Level (1 = Sad, 2 = Neutral, 3 = Happy)")
    plt.title("Daily Mood")
    plt.show()

def Monthly_Expense_Chart():
    labels = ["Food", "Transport", "Entertainment"]
    colors = ["red", "yellow", "blue"]

    amount1 = float(input("How much did food cost: "))
    amount2 = float(input("How much did Transport cost: "))
    amount3 = float(input("How much did Entertainment cost: "))
    
    total = amount1 + amount2 + amount3
    
    cost = [(amount1 / total) * 100, (amount2 / total) * 100, (amount3 / total) * 100]  

    plt.pie(cost, labels, colors)
    plt.title("Monthly Expense Chart")
    plt.show()


def Weather():
    days = list(range(1, 13))


    city1_temps = [15, 14, 11, 10, 13, 16, 17, 20, 23, 20, 18, 15]
    city2_temps = [5, 10, 13, 15, 13, 12, 15, 14, 16, 18, 20, 21]


    plt.plot(days, city1_temps, label="City 1", marker='o', linestyle='-')
    plt.plot(days, city2_temps, label="City 2", marker='s', linestyle='-')
    plt.xlabel("Day of the Month")
    plt.ylabel("Temperature")
    plt.title("Weather Temperature Over a year")
    plt.grid()
    

    plt.show()

while True:

    print("Emotion: 1")
    print("Monthly Chart: 2")
    print("Weather: 3")

    ans = int(input("Pick a number: "))

    if ans == 1:
        Emotion()
    elif ans == 2:
        Monthly_Expense_Chart()
    elif ans == 3:
        Weather()
    else:
        print("That is not an option")