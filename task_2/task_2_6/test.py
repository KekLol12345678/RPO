print("hello")
n = input()
print(n)

direction = input("Выберите направление (LEFT, RIGHT, DIRECT): ").strip().upper()

if direction == "LEFT":
    print ("Себя потеряешь, коня спасешь")
elif direction == "RIGHT":
    print (" Коня потеряешь, себя спасешь")
elif direction == "DIRECT":
    print ("И себя, и коня потеряешь")
