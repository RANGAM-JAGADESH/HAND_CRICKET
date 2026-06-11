import random
import time
welcome = "      ------Welcome to hands cricket game-------    ".upper()
print(welcome)
print("ITS TIME FOR THE TOSS".center(50))
choices =["head","tail"]
coin = random.choice(["head","tail"])
player_toss = input("choose a head or tail: ").strip().lower()
if player_toss not in choices:
    print("Invalid choice. Please choose 'head' or 'tail'.")
else:
    print(f"you chooses {player_toss}")
    if player_toss in coin:
        print(f"you won the toss {coin}")
        decision = input("what you are elected to start[Bat/Bowl]").strip().lower()
        print(f"As a player, you choosen to {decision}")
    else:
        print(f"opponent won the toss =>{coin}<=")
        decision = random.choice(["Bat","Bowl"])
        time.sleep(2)
        print(f"opponent choosen to {decision}")
    
if decision == "bat":
    print("YOU ARE BATTING FIRST.center(50)")
    player_score = 0
    while True:
        player_bat_input = int(input("Enter your batting score(0-6): "))
        if player_bat_input < 0 or player_bat_input > 6:
            print("Invalid Bat input. Please enter a number between 0 and 6.")
            continue
        computer_bowl_input = random.randint(0,6)
        print(f"Computer bowled: {computer_bowl_input}")
        if player_bat_input == computer_bowl_input:
            print("Player is out, Umpire raises his finger")
            time.sleep(1)
            print("player goes to dugout")
            time.sleep(1)
            print("Nex batsman on his striker, ready to face the ball")
        else:
            player_score+=player_bat_input
            print(f"player score added {player_bat_input} runs")
        print(f"Your final score is {player_score} ")
            
    print("Second Innings going to start now! By computer")
    time.sleep(2)
    computer_Score = 0 
    while True:
        
        player_bowl_input = int(input("As a bowler you can choose a bowl Number from (1-6)"))
        if player_bowl_input < 0 or player_bowl_input>6:
            print('''Invalid Bowl input, you can choose a valid bowl number,
otherwise umpire gives NoBall then batsman will get one run extra''')
            computer_Score +=1
            print(f"One run added extra in opponent team score, now score is{computer_Score}")
        computer_bat_input = random.randint(1,6)
        print(f"your opponent team batting run is {computer_bat_input}")
        
        if player_bowl_input == computer_bat_input :
            # print("Total computer Score is {computer_Score}")
            print("ComputerPlayer is out, Umpire raises his finger")
            time.sleep(1)
            print("oppoenet player goes to dugout")
            time.sleep(1)
            # print("Nex opponent batsman on his striker, ready to face the ball")
        else:
            computer_Score+=computer_bat_input
            print(f"Computer bat runs added {computer_bat_input} into total score")
            if computer_Score > player_score:
                break
#         if computer_Score > player_score:
#             wining_runs = computer_Score - player_score
#             print(f"Computer Won the match by {wining_runs} runs ")
#         elif computer_Score == player_score :
#             print("match tied")
else:
    print("You won the toss elected to bowl first, computer is ready to start the first innings")
    computer_Score = 0 
    while True:
        player_bowl_input = int(input("As a bowler you can choose a bowl Number from (1-6):"))
        if player_bowl_input < 0 or player_bowl_input>6:
            print('''Invalid Bowl input, you can choose a valid bowl number,
otherwise umpire gives NoBall then batsman will get one run extra''')
            computer_Score +=1
            print(f"One run added extra in opponent team score, now score is{computer_Score}")
        computer_bat_input = random.randint(1,6)
        print(f"your opponent team batting run is {computer_bat_input}")
        
        if player_bowl_input == computer_bat_input :
            print(f"Total computer Score is {computer_Score}")
            print("ComputerPlayer is out, Umpire raises his finger")
            time.sleep(3)
            print("opponenet player goes to dugout")
            time.sleep(3)
            # print("Nex opponent batsman on his striker, ready to face the ball")
            print(f"Total Score is {computer_Score} Runs")
            break
        else:
            computer_Score+=computer_bat_input
            print(f"Computer bat runs added {computer_bat_input} into total score") 
            
            print(f"Total Score is {computer_Score}")
    
    print(f"Total score by computer team is {computer_Score}")
    time.sleep(5)
    print("first inning completed!")
    print("Second Innings going to start now! By player as a you bro")
    time.sleep(2)
    player_score = 0
    print("you are batting  right now".center(50))
    while True:
        player_input_bat = int(input("Enter a run by you from 0 to 6 runs: "))
        if player_input_bat < 0 or player_input_bat > 6 :
            print('''Invalid Bowl input, you can choose a valid bowl number,
otherwise umpire gives NoBall then batsman will get one run extra''')
            player_score+=1
        computer_bowl = random.randint(1,6)
        print(f"computer bowled {computer_Score}")
        
        if player_input_bat == computer_bowl:
            # print("")
            print("Player is out, Umpire raises his finger")
            time.sleep(1)
            print(" player goes to dugout")
            time.sleep(1)
            # print("Nex opponent batsman on his striker, ready to face the ball")
        else:
            player_score+= player_input_bat
            print(f"your score added {player_input_bat} into total")
            if player_score > computer_Score:
                break
            
print("Waiting for some time for match results")
time.sleep(2)
print("HAND CRICKET MATCH RESULTS")
if player_score > computer_Score:
    forecast = player_score - computer_Score 
    print(f"you won the match by {forecast} runs")
    print("Congrats guys well played, All the best for next matches")
elif computer_Score > player_score:
    forecast = computer_Score - player_score
    print(f"computer won the match by x{forecast} Runs")
else:
    print("Match tied between you guys")


print("Hands criket ends".center(50))