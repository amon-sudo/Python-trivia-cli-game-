import random
from rich import print



questions ={
    "Who was the first Roman empire?": "Octavian Caeser",
    "How old was Mozart when he died?":"35",
    "Was Hitler right?":"Yes",
    "Are ever getting to the stars?": "very hard",
    "What might be the distance from earth to moon?": "400k kilometres",
    "Are aliens even real?": "Yes"
}



def python_trivia_game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0
    # print(questions.items())
    print("[white]HELLO, PLAY MY GAME TO DFETERMINE YOUR IQ[/white]")
    
    
    selected_questions = random.sample(questions_list, total_questions)
    
    for i, question in enumerate(selected_questions):
        print(f"{i +1}. {question}")
        
        user_answer = input("Enter your weird Answer: ").lower().strip()
        
        
        correct_answer = questions[question]
        
        if user_answer == correct_answer.lower():
            print("\n [green] Correct you dummy [/green]")
            score+=1
            
        else:
            print(f"Wrong answer you dummy, the correct answer is {correct_answer} ")
        
    
    
    print(f"Game Over!. Your Weird Score is [yellow] {score}/5[/yellow] ")
    
    
python_trivia_game()