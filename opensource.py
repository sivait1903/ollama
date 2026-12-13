import ollama

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    r = ollama.chat(model="qwen2:0.5b",
                    messages=[{"role": "user", "content": user_input}])
    print("\nAssistant:", r["message"]["content"])