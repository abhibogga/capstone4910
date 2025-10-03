from openai import OpenAI

client = OpenAI(api_key="NOTSHOWINGHERE")

messages = [{"role": "system", "content": "You are a friendly chatbot."}]

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    reply = response.choices[0].message.content
    print("ChatGPT:", reply)

    messages.append({"role": "assistant", "content": reply})
