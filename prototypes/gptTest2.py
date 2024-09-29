from dotenv import load_dotenv 
import os
from openai import OpenAI 

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')  # Ensure this is the correct name in your .env

client = OpenAI(api_key=api_key)

system_content = (
    "You are a master storyteller writing an adventure story set in a fantasy world. "
    "Your task is to judge whether the user's chosen tool will help them survive each scenario. "
    "The response should be 2-3 sentences. "
    "If successful, end with the phrase 'success!' exactly as is, then continue the story by presenting the next, more difficult scenario. "
    "If the tool fails, the user dies and the story ends. "
    "Scenarios start easy and each becomes progressively harder. "
    "Start with an easy scenario where almost any tool can help the user survive."
)

messages = [{"role": "system", "content": system_content}]

def get_completion(messages, model="gpt-4"):
    response = client.Completion.create(
        model=model,  # Use a valid model name
        messages=messages    
    )
    return response.choices[0].message.content.strip()

def extract_success(reply):
    """
    Extracts the success flag from the assistant's reply.
    """
    if "success!" in reply:
        return True
    else:
        return False

count = 0
while count < 5:
    user_input = input("User: ")
    if user_input.strip():
        messages.append({"role": "user", "content": user_input})
        reply = get_completion(messages)
        print(f"ChatGPT: {reply}")
        messages.append({"role": "assistant", "content": reply})
        success = extract_success(reply)
        if not success:
            print("Game over. You did not survive the scenario.")
            break
        count += 1
    else:
        print("Please enter a valid tool.")
