import openai
import os

# Set your OpenAI API key here or via environment variable
openai.api_key = os.getenv("OPENAI_API_KEY") or "
def chat():
    print("ChatGPT Terminal Chatbot (type 'exit' to quit)\n")
    messages = [{"role": "system", "content": "You are a helpful assistant."}]

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",  # Use "gpt-4" if your API key has access
                messages=messages
            )
            reply = response.choices[0].message["content"].strip()
            messages.append({"role": "assistant", "content": reply})
            print(f"ChatGPT: {reply}\n")
        except Exception as e:
            print(f"Error: {e}")
            break

if __name__ == "__main__":
    chat()
