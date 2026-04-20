# Terry Norman
# April 16, 2026
# LLM_LAB1
# This Program is asimple Quiz game that asks the user questions, checks their answers, keeps scores, and scores the final result.

def ask_question(question, correct_answer):
    """Ask one question and return 1 if correct, 0 if wrong."""
    user_answer = input(question + "").strip().lower()

    if user_answer ==correct_answer.lower():
        print("Correct!\n")
        return 1
    else:
        print(f"Wrong. The correct answer is {correct_answer}.\n")
        return 0
    
def main():
    """Run the Quiz Game."""
    score = 0
    
    print("Welcome to the Quiz Game!")
    print("Time to play, Answer the following Questions if you can:\n")

    score += ask_question("1. What was the name of the famous ship sank on it's trip across the Atlantic ocean?","Titanic")
    score += ask_question("2. Who is the Caped Crusader that projects Gotham City?","Batman")
    score += ask_question("3. What animal is known as the fastest land animal?","Cheetah")                   
    score += ask_question("4. What Asian country is known as the land of the raising sun?","Japan")
    score += ask_question("5. What is one of the state nicknames of North Carolina?","Tar Heel")
    score += ask_question("6. Who is Peter Paker?","Spider-Man")
    score += ask_question("7. Where does the battleship the USS North Carolina currently rest?","Wilmington, NC")                                            
    score += ask_question("8. Who lives in a pineapple under the sea?","Spongebob Squarepants")
    score += ask_question("9. What cult classic movie features two highschool friends traveling through time in a phone booth?","Bill & Ted's Excellent Adventure")
    score += ask_question("10. What is the highest climbable mountain peak in the world?","Mt.Everest")

    print("Quiz Complete!")
    print(f"Your final score is {score} out of 10.")

    if score == 10:
        print("Excellent Job") 
    elif score >= 8:
        print("Well Done!")
    elif score >= 6:
        print("Almost There!")
    else:
        print("Better Luck next Time!")

# Run The Program
main()                                                               