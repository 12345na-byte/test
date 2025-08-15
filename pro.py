

# temp = 25
# is_raining = False

# if temp>25 or temp< 0 or is_raining:
#     print("The outdoor event is closed")
# else:
#     print("The outdoor event is still scheduled")

temp = 28

is_sunny = False

if temp >= 28 and is_sunny:
    print("It is Hot 🥵 outside")
    print("It is sunny ☀️")
elif temp<=0 and is_sunny:
    print("It is Cold outside 🥶")
    print("It is sunny ☀️")
elif temp < 28 and temp > 0 and is_sunny:
    print("It is Warm outside 😊")
    print("It is sunny ☀️")
elif temp >= 28 and not is_sunny:
    print("It is Hot 🥵 outside")
    print("It is Cloudy ☁️")
elif temp<=0 and not is_sunny:
    print("It is Cold outside 🥶")
    print("It is Cloudy ☁️")
elif temp < 28 and temp > 0 and not is_sunny:
    print("It is Warm outside 😊")
    print("It is Cloudy ☁️")