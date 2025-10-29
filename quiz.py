#------- library
import time
#------- quiz dictionary
easy = [
        {"question": "What is the capital city of France?", "options": ["A)Rome","B) Madrid","C)Paris","D) Berlin"],"answer": "d"},
        {"question": "How many continents are there in the world?", "options": ["A)5","B)6","C)7","D)8"],"answer": "c"}
]
medium = [
        {"question":"Which planet is known as the “Red Planet”?", "options": ["A)Venus","B)Jupiter","C)Mars","D)Saturn"], "answer":"c"},
        {"question":"Who wrote the play Romeo and Juliet?", "options": ["A)Charles Dickens","B)William Shakespeare","C)Mark Twain","D)Leo Tolstoy"], "answer":"b"}
]
hard = [
        {"question": "What is the smallest country in the world by area?", "options": ["A)Monaco","B)Vatican City","C)San Marino","D)Liechtenstein"],"answer": "b"},
        {"question": "Which element has the chemical symbol “W”?", "options": ["A)Tungsten","B)Silver","C)Tin","D Nickel"],"answer": "a"}
]
#------- body
score = 0
print("(hard,medium,easy)")
#------- selecting level
level = input("enter the level").lower()
if level == "hard":
    select = hard
elif level == "medium":
    select = medium
elif level == "easy":
    select = easy
else:
    print("invalid input!")
#-------- main code
for i in select:
    print("\nyou have ten seconds 10 to answer")
    print(i["question"])
    for o in i["options"]:
        print(o)
    start = time.time()
    choice = input("choose one").lower()
    end = time.time()
    if end - start < 10 and choice == i["answer"]:
        print("you won")
        score += 1
    else:
        score -= 1
        print("you lost")
print(f"your score is {score}")




