readings=[120,95,60,25,10]
for reading in readings:
    print(reading)
    if reading < 30:
        print(f"STOP: obstacle distance is {reading} cm")
        break
    else:
        print("moving forward")
