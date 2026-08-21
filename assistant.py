import tkinter as tk
import asyncio
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from my_agent.agent import root_agent

session_service = InMemorySessionService()
#session = session_service.create_session(app_name="potahto", user_id="ashley")
runner = Runner(
    agent=root_agent,
    app_name="potahto",
    session_service=session_service,
)

async def create_potahto_session():
    session = await session_service.create_session(
        app_name="potahto",
        user_id="ashley",
    )
    return session

session = asyncio.run(create_potahto_session())

window = tk.Tk()
window.title("Potahto :3")
window.geometry("600x500")

greeting_message = tk.Label(window, text="Hi ash", font = ("Arial", 24))
greeting_message.pack(pady=30)

chat_box = tk.Text(window, height = 15, width=66, font=("Arial",12))
chat_box.pack(padx=20,pady=10)

chat_box.insert(tk.END, "Potahto: hi ash, what can i help you with?\n\n")
chat_box.config(state=tk.DISABLED)

message_entry = tk.Entry(window, width=50, font=("Arial", 12))
message_entry.pack(side=tk.LEFT,padx=(20,5),pady=20)
async def ask_potahto(message):
    content = types.Content(
        role="user",
        parts = [
            types.Part(text=message)
        ]
    )
    response_text = ""
    
    async for event in runner.run_async(
        user_id="ashley",
        session_id=session.id,
        new_message=content,
    ):
        if event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    response_text += part.text
    return response_text
   
def send_message():
    message = message_entry.get()
    
    if message.strip() == "":
        return
    
    chat_box.config(state=tk.NORMAL)
    
    chat_box.insert(tk.END, f"you: {message}\n")
    #chat_box.insert(tk.END, "Potahto: recieved :3\n\n")
    response = asyncio.run(ask_potahto(message))
    #display response
    chat_box.insert(tk.END, f"Potahto: {response}\n\n")   
    chat_box.config(state=tk.DISABLED)
    message_entry.delete(0,tk.END)
send_button = tk.Button(window, text="send", command=send_message, font=("Arial",12))
send_button.pack(side=tk.LEFT, padx=5, pady=20)
window.bind('<Return>', lambda event: send_button.invoke())

window.mainloop()