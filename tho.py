import random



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
    print("hello")
    
    
    selected_questions = random.sample(questions_list, total_questions)
    
    for i, question in enumerate(selected_questions):
        print(f"{i +1}. {question}")
        
        uer_answer = 
    
    
    
    
    
python_trivia_game()