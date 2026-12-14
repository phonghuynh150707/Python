import random

player_score = 0
bot_score = 0
round_num = 1
while player_score < 3 and bot_score < 3 and round_num <= 5:
    print(f"ROUND: {round_num}")
    round_num += 1 
    player = input("KÉO, BÚA, BAO: ")
    while player not in ["KÉO", "BÚA", "BAO"]:
        player = input("KÉO, BÚA, BAO: ")
    bot = random.choice(["KÉO", "BÚA", "BAO"])
    print(f"Bạn chọn {player}, còn Bot chọn {bot}! ....")
    if player == bot:
        print("Hòa hiệp này!")
    elif (
        (player == "BÚA" and bot == "KÉO")
        or (player == "BAO" and bot == "BÚA")
        or (player == "KÉO" and bot == "BAO")
    ):
        player_score += 1
        print("Bạn thắng hiệp này!")
    else:
        bot_score += 1
        print("Bot thắng hiệp này!")
if player_score > bot_score:
    print("You win!")
elif player_score == bot_score:
    print("Draw!")
else:
    print("You lose!")
    
