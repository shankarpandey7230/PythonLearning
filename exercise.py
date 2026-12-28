# # # Create a python program capable of greeting you with Good Morning, Good Afternoon and Good Evening. Your program should use time module to get the current hour. Here is a sample program and documentation link for you:

# # # import time
# # # t= time.strftime('%H:%M:%S')
# # # hour = int(time.strftime("%H"))
# # # # hour = int(input("Enter hour:"))
# # # # print(hour)

# # # if(hour>=0 and hour<12):
# # #     print("Good Morning Shankar")
# # # elif(hour>=12 and hour<17):
# # #     print("Good Afternoon Pandey")
# # # print("Good Night Sir!")



# # # Create a program capable of displaying questions to the user like KBC. Use List data type to store the questions and their correct answers. Display the final amount the person is taking home after playing the game.
# # # questions =["Which keyword is used to define a function in Python?",
# # #     "Which data type in Python is ordered and mutable?",
# # #     "What does len([10, 20, 30, 40]) return?",
# # #     "Which built-in function gets user input as a string?",
# # #     "What is the output of 2 ** 3 in Python?"
# # # ]

# # # options=[
# # #     ["A. func", "B. def", "C. function", "D. lambda"],
# # #     ["A. Tuple", "B. Set", "C. List", "D. FrozenSet"],
# # #     ["A. 3", "B. 4", "C. 100", "D. Error"],
# # #     ["A. scan()", "B. read()", "C. get()", "D. input()"],
# # #     ["A. 6", "B. 8", "C. 9", "D. 5"]
# # # ]
# # # answers = ["B", "C", "B", "D", "B"]
# # # prizes = [1000, 5000, 10000, 25000, 50000]
# # # take_home = 0


# # # print("Welcome to KBC (Python Edition)")
# # # print("Answer A, B, C, or D to win cash prizes.\n")


# # # for i in range(len(questions)):
# # #     print(f"Question {i+1} for ${prizes[i]:,}")
# # #     print(questions[i])
# # #     for opt in options[i]:
# # #         print("", opt)

# # # user_ans= input("Enter your answer(A/B/C/D):").strip().upper()
# # # if user_ans == answers[i]:
# # #     take_home= prizes[i]
# # #     print(f"Correct! You won ${take_home:,}.\n")
# # # else:
# # #     print(f"Wrong answer! The correct answer was {answers[i]}.")
# # #     print("Game Over! \n")

# # # print("="*40)
# # # print(f"Final amount :${take_home}")
# # # print("="*40)

# # # questions = [
# # #     "Which keyword is used to define a function in Python?",
# # #     "Which data type in Python is ordered and mutable?",
# # #     "What does len([10, 20, 30, 40]) return?",
# # #     "Which built-in function gets user input as a string?",
# # #     "What is the output of 2 ** 3 in Python?"
# # # ]

# # # options = [
# # #     ["A. func", "B. def", "C. function", "D. lambda"],
# # #     ["A. Tuple", "B. Set", "C. List", "D. FrozenSet"],
# # #     ["A. 3", "B. 4", "C. 100", "D. Error"],
# # #     ["A. scan()", "B. read()", "C. get()", "D. input()"],
# # #     ["A. 6", "B. 8", "C. 9", "D. 5"]
# # # ]

# # # answers = ["B", "C", "B", "D", "B"]
# # # prizes = [1000, 5000, 10000, 25000, 50000]

# # # take_home = 0

# # # print("Welcome to KBC (Python Edition)!")
# # # print("Answer A, B, C, or D to win cash prizes.\n")

# # # for i in range(len(questions)):
# # #     print(f"Question {i + 1} for ₹{prizes[i]:,}:")
# # #     print(questions[i])
# # #     for opt in options[i]:
# # #         print(" ", opt)

# # #     user_ans = input("Enter your answer (A/B/C/D): ").strip().upper()

# # #     if user_ans == answers[i]:
# # #         take_home = prizes[i]
# # #         if(i==2):
# # #             take_home=10000
# # #         print(f"Correct! Your current winning amount is ₹{take_home:,}.\n")
# # #     else:
# # #         print(f"Wrong answer! The correct answer was {answers[i]}.")
# # #         print("Game over!\n")
# # #         break

# # # print("=" * 40)
# # # print(f"Final take-home amount: ₹{take_home:,}")
# # # print("=" * 40)


# # Write a python program to translate a message into secret code language. Use the rules below to translate normal English into secret code language
# # Coding:
# # if the word contains atleast 3 characters, remove the first letter and append it at the end now append three random characters at the starting and the end else: simply reverse the string

# # Decoding:
# # if the word contains less than 3 characters, reverse it else: remove 3 random characters from start and end. Now remove the last letter and append it to the beginning

# # # Your program should ask whether you want to code or decode
# # import random
# # import string


# # def random_chars(length: int = 3) -> str:
# #     return "".join(random.choices(string.ascii_lowercase, k=length))


# # def encode_word(word: str) -> str:
# #     if len(word) >= 3:
# #         rotated = word[1:] + word[0]
# #         return random_chars(3) + rotated + random_chars(3)
# #     return word[::-1]


# # def decode_word(word: str) -> str:
# #     if len(word) < 3:
# #         return word[::-1]
# #     core = word[3:-3]
# #     return core[-1] + core[:-1]


# # def translate_message(message: str, mode: str) -> str:
# #     words = message.split()
# #     if mode == "code":
# #         return " ".join(encode_word(w) for w in words)
# #     if mode == "decode":
# #         return " ".join(decode_word(w) for w in words)
# #     raise ValueError("Invalid mode. Choose 'code' or 'decode'.")


# # def main() -> None:
# #     while True:
# #         choice = input("Do you want to 'code' or 'decode'? ").strip().lower()
# #         if choice in ("code", "decode"):
# #             break
# #         print("Please enter 'code' or 'decode'.")

# #     message = input("Enter your message: ")
# #     result = translate_message(message, choice)
# #     print(f"Result ({choice}): {result}")


# st = input("Enter message:")
# words = st.split(" ")
# coding = input("1 for Coding or 0 for Decoding")
# coding = True if (coding=="1") else False
# print(coding)
# if(coding):
#   nwords = []
#   for word in words:
#     if(len(word)>=3):
#       r1 = "dsf"
#       r2 = "jkr"
#       stnew = r1+ word[1:] + word[0] + r2
#       nwords.append(stnew)
#     else:
#       nwords.append(word[::-1])
#   print(" ".join(nwords))

# else:
#   nwords = []
#   for word in words:
#     if(len(word)>=3): 
#       stnew = word[3:-3]
#       stnew = stnew[-1] + stnew[:-1]
#       nwords.append(stnew)
#     else:
#       nwords.append(word[::-1])
#   print(" ".join(nwords))




# Snake, Water and Gun is a variation of the children's game "rock-paper-scissors" where players use hand gestures to represent a snake, water, or a gun. The gun beats the snake, the water beats the gun, and the snake beats the water. Write a python program to create a Snake Water Gun game in Python using if-else statements. Do not create any fancy GUI. Use proper functions to check for win.
#
# import random
#
# def check_winner(computer, player):
#     if computer == player:
#         return "draw"
#
#     elif player == "gun" and computer == "snake":
#         return "player"
#
#     elif player == "water" and computer == "gun":
#         return "player"
#
#     elif player == "snake" and computer == "water":
#         return "player"
#
#     else:
#         return "computer"
#
#
# # Main game
# choices = ["snake", "water", "gun"]
#
# computer_score = 0
# player_score = 0
#
# print("Welcome to Snake, Water and Gun Game!")
# print("Choose: snake, water, or gun")
# print("Type 'quit' to exit the game.")
#
# while True:
#     player = input("\nEnter your choice: ").lower()
#
#     if player == "quit":
#         break
#
#     if player not in choices:
#         print("Invalid choice! Please try again.")
#         continue
#
#     computer = random.choice(choices)
#
#     print("You chose:", player)
#     print("Computer chose:", computer)
#
#     result = check_winner(computer, player)
#
#     if result == "draw":
#         print("It's a draw!")
#
#     elif result == "player":
#         print("Congratulations! You win!")
#         player_score += 1
#
#     else:
#         print("Computer wins!")
#         computer_score += 1
#
#     print("Your score:", player_score)
#     print("Computer score:", computer_score)
#
# print("\nGame Over!")
# print("Final Score:")
# print("Your score:", player_score)
# print("Computer score:", computer_score)


# Write a Library class with no_of_books and books as two instance variables. Write a program to create a library from this Library class and show how you can print all books, add a book and get the number of books using different methods. Show that your program doesnt persist the books after the program is stopped!
#
#
# class Library:
#     def __init__(self):
#         self.noBooks = 0
#         self.books = []
#     def addBook(self, book):
#         self.books.append(book)
#         self.noBooks = len(self.books)
#
#     def showBooks(self):
#         print(f"The libray has got {self.noBooks} books. The books are ")
#         for book in self.books:
#             print(book)
#
# l1 = Library()
# l1.addBook("Harry Potter")
#
# l1.showBooks()



# Write a program to clear the clutter inside your folder on your computer .  You should use os module to rename all the png images from 1.png all the way till n.png where n is the number of png files in that folder. Do the same for other file formats. For example:
#
# sfdsf.png --> 1.png
# vfsf.png --> 2.png
# this.png --> 3.png
# design.png --> 4.png
# # name.png --> 5.png

# import os
#
# files = os.listdir("clutteredFolder")
# i = 1
# for file in files:
#   if file.endswith(".png"):
#     print(file)
#     os.rename(f"clutteredFolder/{file}", f"clutteredFolder/{i}.png")
#     i = i + 1


# Write a program to manipulate pdf files using pyPDF. Your programs should be able to merge multiple pdf files into a single pdf. You are welcome to add more functionalities

# pypdf is a free and open-source pure-python PDF library capable of splitting, merging, cropping, and transforming the pages of PDF files. It can also add custom data, viewing options, and passwords to PDF files. pypdf can retrieve text and metadata from PDFs as well.




# Write a program to pronounce list of names using win32 API. If you are given a list l as follows:
#
# l = ["Rahul", "Nishant", "Harry"]
# Your program should pronouce:
#
# Shoutout to Rahul
# Shoutout to Nishant
# Shoutout to Harry
# Note: If you are not using windows, try to figure out how to do the same thing using some other package

# For Mac
# from os import system
# names = ["StupidProgramm1","AayushGarg15", "Yuniek", "NiteshUpadhyay2", "RAMESHKUMAR69", "AshishKushwaha4", "AshokBhatt", "MILLANDREME", "ValorantAccoun4", "Sanjeevthakur8", "vivekRaogaddema", "NilutpalBaruah", "Priyanshu48", "KenZi2", "RahulGoyal14", "KartikeySurbhi", "AnirbanPati", "RohanPudasaini", "TechBlogs", "joelthomas1103", "dhairyapawaia", "PrithviSingh15", "GoogolChad", "Moinhusen", "mahi98989897", "Blitzfan1", "umang001", "AvijitManna1", "Mr-NeonNeon", "MaryamTatheer", "NishantJaiswal2", "AnonymousBuddy1", "MaryamTatheer", "GyanKumar1", "StarVipin", "vivekRaogaddema", "RaviSharma34", "AhsanTariq3", "gagankj", "ProgrammerShray", "AvijitDey5", "Anshuman097", "AnchalGupta9", "StupidProgramm1", "HimanshuKumar96", "hnxpriyanshu", "MaxM50", "piyushgoyall", "DEMANDHERE", "KrishnaAnand2", "SurajVishwaka10", "NominathKuwar", "firozeeIII", "jawad9899", "ArunavaAdhikari", "Quazi-Misbah-Raza", "HistoricMind", "Rajbir98", "AkshayNivate", "vivekRaogaddema", "maanitgill", "krushnsinh", "universelhome", "OPGAMEROPGAMERm", "universelhome", "learningtocodewithabdullah", "Abdullah426351", "SagarPathak3", "SAMARTH-VERMA", "PrithvirajPati3", "SAURABHTRIPATH6", "SumanRajak", "Swayam2004", "Joydip2002", "PulkitPareek", "RatnakarGautam221b", "tassawerzaidi", "GRyHacker", "uatta8088", "Athcode", "PrasoonShrivast", "piyushgoyall", "Saptak291", "PratyakshDhankh", "ZayanAhmad2", "Ali-RazaRaza9", "TridevJha", "KrrishHalder", "HeroProgrammin1", "Sanjeev-Kumar78", "AryanKushwaha2", "GalluBhai", "AB265", "AayushGarg15", "StupidProgramm1", "dheerajkumar68", "ArpitJaiswal2", "Fighters006", "AviPandit", "mrz004", "AviPandit", "MihirSingh4", "Nks-hkhk", "msCoder5", "SURAJGUSAIN1", "DivyanandPandey", "AhmadShuja", "JaydeepSindhav", "Champ7239", "piyushgoyall", "Joydip2002", "MukulVerma8745", "V-Durgeshwar-Ra", "SaacheKapoor", "41-GauravGaurav", "VeersinghZanka1", "LegendVibhu", "YashAgr", "vivekRaogaddema", "Priyanshu-kundu", "iamarghamallick", "samad90", "iamarghamallick", "MukulVerma8745", "MaxM50", "ItZgooseBoy", "piyushgoyall", "pavanteja14", "sologamerq1", "YugamTiwana", "piyushgoyall", "ShubhamSaini12", "AvishJain24", "ItZgooseBoy", "Iswastikmishra", "srisridmulti", "AvishJain24", "MFaizan3", "anukoolchauhan", "codeWithPrawar", "ArshitRupani", "Muhammad-Anas11"]
# for name in names:
#   system(f'say Shoutout to {name}')


# Use the NewsAPI and the requests module to fetch the daily news related to different topics. Go to: https://newsapi.org/ and explore the various options to build you application

#
# import requests
# import json
#
# query = input("What type of news are you interested in? ")
# url = f"https://newsapi.org/v2/everything?q={query}&from=2023-01-28&sortBy=publishedAt&apiKey=YOUR_API_KEY"
# r = requests.get(url)
# news = json.loads(r.text)
# # print(news, type(news))
# for article in news["articles"]:
#     print(article["title"])
#     print(article["description"])
#     print("--------------------------------------")



# Write a python program which reminds you of drinking water every hour or two. Your program can either beep or send desktop notifications for a specific operating system