import random
trivia_dict = {
    'What is the largest mammal?' : 'blue whale',
    'What is the first name of the main character in the first hunger games movie?' : 'katniss',
    'What is the last month of the year?' : 'december',
    'Where were the 2000s Olympics held?' : 'australia',
    'Who was the first president of the U.S.?' : 'george washington'}
points = 0

def rand_question():
    '''Use the random module to select a questions from the list of keys
    and return the chosen question'''
    question_list = list(trivia_dict.keys())
    chosen_question = random.choice(question_list)
    return chosen_question

def get_answer(chosen_question):
    '''Cast the chosen question into an input function to get the user's answer
    reuturn the user's answer'''
    user_answer = input(chosen_question).lower()
    return user_answer

def check_answer(chosen_question,user_answer):
    global points
    for question, answer in trivia_dict.items():
        if question == chosen_question:
            if answer == user_answer:
                points += 10
                print("Correct!")
                print(f"You have {points} points!")
            else:
                print("Incorrect!")
                print(f"You still have {points} points.")
        else:
            continue         
def main():
    #create loop
    while True:
        #ask user a random question and get input
        x = rand_question()
        #check if the answer is correct
        y = get_answer(x)
        check_answer(x,y)
        trivia_dict.pop(x)
        if not trivia_dict:
            print("You have answered all of the questions!")
            break
        play_again = input("Would you like to play again?(y/n) ")
        if play_again == 'y':
            continue
        if play_again == 'n':
            break
    print("Thank you for playing!", end="")
    print(f" Your final score is {points} points.")
        #ask user iif they would like to continue playing
            #if yes,repreat loop
            #if no, stop
    #print("Thank you for playing")
    #print(f"Your final score is {score} points")

if __name__=="__main__":
    main()
   