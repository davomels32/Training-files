# Daily Mood Tracker App

import matplotlib.pyplot as plt
from datetime import datetime, time

def get_mood_input():
    moods = []
    days = 3
    for i in range(days):
        mood = input(f"Enter your mood for day {i + 1} (Happy, Sad, Neutral): ")
        moods.append(mood)
    return moods

def plot_mood(moods):
    days = [datetime.now() - time(days=i) for i in range(len(moods))]
    mood_values = [1 if mood == "Happy" else 0 if mood == "Sad" else 0.5 for mood in moods]

    plt.plot(days, mood_values, marker='o')
    plt.title('Daily Mood Tracker')
    plt.xlabel('Date')
    plt.ylabel('Mood Level')
    plt.xticks(rotation=45)
    plt.yticks([0, 0.5, 1], ['Sad', 'Neutral', 'Happy'])
    plt.grid()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    moods = get_mood_input()
    plot_mood(moods)
    
#Expense Chart
import matplotlib.pyplot as plt

categories = ['Food', 'Transport', 'Entertainment', 'Utilities', 'Others']
daily_spending = [30, 20, 50, 40, 10]

plt.title('Monthly Expense Chart')
plt.axis('equal')
plt.show()

#Weather App

import matplotlib.pyplot as plt

days = list(range(1, 31))
city1_temps = [30, 32, 31, 29, 28, 30]
city2_temps = [25, 26, 27, 28, 29, 30]

plt.plot(days, city1_temps, label='City 1', color='blue', marker='o')
plt.plot(days, city2_temps, label='City 2', color='red', marker='o')

plt.title('Daily Temperature Comparison for Two Cities')
plt.xlabel('Days of the Month')
plt.ylabel('Temperature (°C)')
plt.xticks(days)
plt.legend()
plt.grid()

plt.show()
