from groq2 import gen_response


def reinforcement_learning_activity():
    print("-----------REINFORCEMENT LEARNING ACTIVITY-----------")
    prompt = input("Enter a prompt for the AI model(e.g describe the lion): ")
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return


    initial_response = gen_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"\n Initial AI Response: {initial_response}")

    try:
        rating = int(input("Enter a rating from 1 to 5 : ").strip())
        if rating <1 or rating >5:
            print("Invalid rating . Using 3 as default.")
            rating = 3

    except ValueError:
        print("Invalid input.")
        rating = 3

    feedback = input("Provide feedback for improvement: ").strip()
    improved_response = f"{initial_response} (Improved with your feedback : {feedback})"
    print(f"Improved response ---->   {improved_response}")

    print("\n Reflection")
    print("How did the model's response change based on your feedback")
    print("How does RL help AI to improve its performence overtime?")



def role_based_prompt_activity():
    print("\n ---------------ROLE-BASED PROMPT ACTIVITY----------------")
    category = input("Enter a category(e.g science, history, maths): ").strip()
    item = input(f"Enter a specific item within {category} (e.g photosynthesis for science): ").strip()

    if not category or not item:
        print("Please fill both feilds to run the activity.")
        return
    teacher_prompt = f"You are a teacher, explain {item} in simple terms."
    expert_prompt = f"You are an expert in {category}, explain {item} in a detailed and technical manner."

    teacher_response = gen_response(teacher_prompt, temperature=0.3, max_tokens=1024)
    expert_response = gen_response(expert_prompt, temperature=0.3, max_tokens=1024)
    



    print(f"\n -----------Teacher's Response-----------\n {teacher_response}")
    print(f"\n -----------Expert's Response-----------\n {expert_response}")


    print("\n Reflection")
    print("How did the responses differ between the teacher and the expert?")
    print("How can Role-based prompts help tailor Ai response for different contexts?")



def run_activity():
    print("\n -----AI Learning activity-----")
    print("Choose an activity:")
    print("1) Reinforcement Learning Activity")
    print("2) Role-based Prompt Activity")

    choice = input("> ").strip()

    if choice=="1":
        reinforcement_learning_activity()
    elif choice=="2":
        role_based_prompt_activity()
    else:
        print("Invalid choice")
        return


if __name__ == "__main__":
    run_activity()
    

