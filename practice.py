# print("pooja")
# print("ritika")
# print("reena")


# def welcome(name):
#     print("welcome:", name)

# welcome("pooja")
# welcome("ritika")
# welcome("reena")


# def add(a, b):
#     return a + b

# result = add(2, 3)
# print(result)


# def greet():
#     print("hello")
# greet()



# def welcome():
#     print("welcome to Nighan2 labs")

# welcome()


# def welcome(name):
#     print("welcome", name)

# welcome("pooja")


# def add(a, b):
#     print(a + b)

# add(10, 20)



#     print(a + b)
# def add(a, b):
#     return a + b

# result = add(10, 20)
# print(result)



# def test():
#     return 10
#     print("hello")


# def calculate(a, b):
#     return a + b, a - b, a * b

# x, y, z = calculate(10, 5)
# print(x)   
# print(y)   
# print(z)   



# def student(name, age):
#     print(name, age)

# student("Pooja", 20)



# student(age=20, name="pooja")



# def student(name, age, course):
#     print(name, age, course)

# student("pooja", age=20, course="BCA") 




# def add(*numbers):
#     total = 0
#     for number in numbers:
#         total += number
#     return total

# print(add(10, 20))
# print(add(10, 20, 30))
# print(add(1, 2, 3, 4, 5))


# def student(**details):
#     print(details)

# student(name="pooja", age=20, course="BCA")



# def example(a, b=10, *args, **kwargs):
#     pass


# def test():
#     x = 10
#     print(x)

# test()



# x = 100

# def test():
#     print(x)

# test()


# def increment():
#     global count
#     count = 1

# increment()


# def test():
#     x = 10

# test()
# print(x)



# def add(a, b):
#     return a + b

# def display():
#     result = add(10, 20)
#     print(result)

# display()



# Python Rainbow Pattern
# import turtle

# pen = turtle.Turtle()
# pen.speed(0)

# colors = ["red", "blue", "green", "purple", "orange"]

# for i in range(100):
#     pen.color(colors[i % len(colors)])
#     pen.forward(i * 5)
#     pen.right(144)

# turtle.done()





# 🌌 Python Magic Spiral

# import turtle

# t = turtle.Turtle()
# t.speed(0)
# turtle.bgcolor("black")

# colors = ["cyan", "magenta", "yellow", "lime", "orange"]

# for i in range(150):
#     t.color(colors[i % 5])
#     t.forward(i * 1.2)
#     t.right(59)

# turtle.done()









# 🌸 Python Digital Flower Generator



# import time

# print("🌸 DIGITAL FLOWER GENERATOR 🌸\n")
# time.sleep(1)

# flower = [
#     "       🌸",
#     "    🌸 🌸 🌸",
#     "  🌸 🌸 🌸 🌸 🌸",
#     "    🌸 🌸 🌸",
#     "       🌸",
#     "       |",
#     "       |",
#     "      / \\",
#     "     /   \\",
#     "    🌿   🌿"
# ]

# for line in flower:
#     print(line)
#     time.sleep(0.3)

# print("\n✨ A little flower, a little happiness! ✨")





# Neon Spiral Art 🌀

# import turtle
# import colorsys

# # Create the screen
# screen = turtle.Screen()
# screen.bgcolor("black")
# screen.title("Neon Spiral Art 🌀")
# screen.setup(width=900, height=800)
# screen.colormode(1.0)
# screen.tracer(0)

# # Create the drawing turtle
# pen = turtle.Turtle()
# pen.speed(0)
# pen.pensize(2)
# pen.hideturtle()

# # Draw the neon spiral
# for i in range(360):
#     hue = (i / 360) % 1.0
#     color = colorsys.hsv_to_rgb(hue, 1.0, 1.0)

#     pen.pencolor(color)
#     pen.forward(i * 0.8)
#     pen.right(91)

#     # Update the drawing gradually
#     if i % 5 == 0:
#         screen.update()

# screen.update()

# # Keep the window open
# turtle.done()






# import turtle
# import random
# import math

# # Create the drawing window
# screen = turtle.Screen()
# screen.setup(900, 700)
# screen.bgcolor("black")
# screen.title("Galaxy Art Generator")
# screen.colormode(255)

# pen = turtle.Turtle()
# pen.hideturtle()
# pen.speed(0)
# pen.penup()

# # Galaxy color palette
# colors = [
#     (170, 90, 255),   # Purple
#     (90, 150, 255),   # Blue
#     (255, 110, 190),  # Pink
#     (120, 220, 255),  # Cyan
#     (255, 255, 255),  # White
#     (255, 190, 100)   # Golden
# ]

# # 1. Draw stars in space
# for _ in range(260):
#     x = random.randint(-440, 440)
#     y = random.randint(-330, 330)
#     size = random.choice([2, 2, 3, 4])

#     pen.goto(x, y)
#     pen.dot(size, random.choice(colors))

# # 2. Create four spiral arms
# arms = 4
# points_per_arm = 190

# for arm in range(arms):
#     offset = (2 * math.pi * arm) / arms

#     for i in range(points_per_arm):
#         angle = i * 0.085 + offset
#         radius = 5 + i * 1.05 + random.uniform(-8, 8)

#         x = radius * math.cos(angle) + random.uniform(-7, 7)
#         y = radius * math.sin(angle) * 0.68 + random.uniform(-7, 7)

#         pen.goto(x, y)
#         pen.dot(random.choice([2, 3, 3, 4, 5]),
#                 random.choice(colors))

# # 3. Draw the glowing-looking galaxy center
# pen.goto(0, 0)
# pen.dot(34, (255, 240, 190))
# pen.dot(22, (255, 210, 240))
# pen.dot(10, (255, 255, 255))

# # 4. Add a title
# pen.goto(0, 300)
# pen.color("white")
# pen.write(
#     "GALAXY ART GENERATOR",
#     align="center",
#     font=("Arial", 20, "bold")
# )

# # Display the artwork
# turtle.done()





# import time
# import random

# print("\033[95m")
# print("╔══════════════════════════════════╗")
# print("║       ✨ MOOD MAGIC ✨           ║")
# print("║     Your Feelings Universe       ║")
# print("╚══════════════════════════════════╝")
# print("\033[0m")

# name = input("🌟 Enter your name: ")
# text = input("💭 How are you feeling today? ").lower()

# moods = {
#     "HAPPY 😊": ["happy", "joy", "excited", "great", "wonderful"],
#     "SAD 🌧️": ["sad", "lonely", "cry", "upset", "unhappy"],
#     "ANGRY 🔥": ["angry", "mad", "furious", "annoyed"],
#     "LOVE 💖": ["love", "lovely", "caring", "affection"],
#     "FEAR 🌙": ["scared", "afraid", "nervous", "fear"],
#     "CALM 🌿": ["calm", "peaceful", "relaxed", "chill"]
# }

# detected = [
#     mood for mood, words in moods.items()
#     if any(word in text.split() for word in words)
# ]

# print("\n🔮 Reading your mood...")
# for i in range(3):
#     print("✨ Discovering feelings" + "." * (i + 1))
#     time.sleep(0.5)

# if detected:
#     mood = detected[0]
# else:
#     mood = "MYSTERY 🌈"

# messages = {
#     "HAPPY 😊": "Keep shining! Your smile makes a difference.",
#     "SAD 🌧️": "Every storm passes. Be gentle with yourself.",
#     "ANGRY 🔥": "Take a deep breath. You deserve some peace.",
#     "LOVE 💖": "Spread kindness wherever you go.",
#     "FEAR 🌙": "You can take things one small step at a time.",
#     "CALM 🌿": "Protect your peace and enjoy this moment.",
#     "MYSTERY 🌈": "Every feeling has a story. Keep exploring yours!"
# }

# print("\n" + "═" * 38)
# print(f"  🌟 MOOD REPORT FOR {name.upper()} 🌟")
# print("═" * 38)

# print(f"\n  Your Mood: {mood}")
# print(f"\n  💌 Message: {messages[mood]}")

# score = random.randint(60, 100)
# filled = score // 10

# print("\n  ⚡ Mood Energy Meter")
# print("  [" + "█" * filled + "░" * (10 - filled) + f"] {score}%")

# print("\n  ✨ Your lucky color:", random.choice(
#     ["Purple 💜", "Blue 💙", "Pink 🩷",
#      "Green 💚", "Yellow 💛"]
# ))

# print("\n" + "🌈 " * 10)
# print("       THANK YOU FOR SHARING! 💖")
# print("🌈 " * 10)












# import random
# import time
# import os

# os.system("cls" if os.name == "nt" else "clear")

# colors = [
#     "\033[91m",  # Red
#     "\033[95m",  # Purple
#     "\033[94m",  # Blue
#     "\033[96m",  # Cyan
#     "\033[93m",  # Yellow
#     "\033[92m"   # Green
# ]

# reset = "\033[0m"

# print("\n" + "=" * 45)
# print("       🌌 COSMIC GALAXY GENERATOR 🌌")
# print("=" * 45)
# print("\nGenerating your universe...\n")

# time.sleep(1)

# for row in range(18):
#     line = ""

#     for col in range(55):
#         chance = random.random()

#         if chance < 0.08:
#             symbol = random.choice(["✦", "*", "+", "."])
#             color = random.choice(colors)
#             line += color + symbol + reset
#         elif chance < 0.085:
#             line += "🌟"
#         else:
#             line += " "

#     print(line)
#     time.sleep(0.08)

# print("\n" + "=" * 45)
# print("       ✨ YOUR UNIVERSE IS READY! ✨")
# print("       Keep dreaming. Keep creating.")
# print("=" * 45)








# import turtle
# import random
# import math

# # 🌌 NEON FRACTAL FLOWER
# screen = turtle.Screen()
# screen.setup(900, 900)
# screen.bgcolor("#050816")
# screen.title("✨ Neon Fractal Universe")
# screen.tracer(0)

# pen = turtle.Turtle()
# pen.hideturtle()
# pen.speed(0)

# colors = [
#     "#00FFFF", "#FF00FF", "#8A2BE2",
#     "#00FF99", "#FFD700", "#FF4D6D",
#     "#7DF9FF"
# ]

# # Draw one beautiful petal
# def draw_petal(size, color):
#     pen.pencolor(color)
#     pen.pensize(1.5)
#     for _ in range(2):
#         pen.circle(size, 60)
#         pen.left(120)
#         pen.circle(size, 60)
#         pen.left(120)

# # Draw colorful flower layers
# for layer in range(7):
#     size = 35 + layer * 13
#     petals = 12 + layer * 4

#     for i in range(petals):
#         pen.penup()
#         pen.goto(0, 0)
#         pen.setheading(i * (360 / petals) + layer * 9)
#         pen.pendown()

#         draw_petal(size, colors[(i + layer) % len(colors)])

# # Draw glowing-style center rings
# for radius in range(15, 111, 12):
#     pen.penup()
#     pen.goto(0, -radius)
#     pen.setheading(0)
#     pen.pendown()
#     pen.pencolor(colors[(radius // 12) % len(colors)])
#     pen.pensize(2)
#     pen.circle(radius)

# # Add tiny colorful stars around the universe
# for _ in range(160):
#     x = random.randint(-420, 420)
#     y = random.randint(-420, 420)

#     if math.sqrt(x*x + y*y) > 200:
#         pen.penup()
#         pen.goto(x, y)
#         pen.pendown()
#         pen.pencolor(random.choice(colors))
#         pen.dot(random.randint(2, 5))

# screen.update()
# turtle.done()







# import random

# secret = random.randint(1, 10)
# print("\n🌈✨ RAINBOW CHALLENGE ✨🌈")
# print("💜 Guess my secret number (1 to 10)!")

# guess = int(input("\n🎯 Enter your guess: "))

# if guess == secret:
#     print("\n🎉🌟 JACKPOT! YOU WON! 🌟🎉")
#     print("🏆 Score: 100 points!")
# elif abs(guess - secret) <= 2:
#     print("\n💛 So close! Almost a rainbow winner!")
#     print("🌈 Secret number:", secret)
# else:
#     print("\n💙 Nice try! Keep playing!")
#     print("✨ Secret number:", secret)

# print("\n💖 Thanks for playing! 💖")






# import time
# import os

# colors = [
#     "\033[91m", "\033[93m", "\033[92m",
#     "\033[96m", "\033[94m", "\033[95m"
# ]
# reset = "\033[0m"

# rainbow = "🌈 R A I N B O W 🌈"

# for i in range(20):
#     os.system("cls" if os.name == "nt" else "clear")
    
#     print("\n" * 3)
#     print(" " * i, end="")

#     for j, char in enumerate(rainbow):
#         print(colors[(i + j) % len(colors)] + char, end="")

#     print(reset)
#     print("\n" * 3)
#     print(" " * 15 + "✨ Spread Happiness ✨")

#     time.sleep(0.15)

# print("\n🌈 Have a colorful day! 💖")





print("InNormal Pyramid")
for i in range(5):
    X="*"
    X=X*i
    print(f'{X:^10}')