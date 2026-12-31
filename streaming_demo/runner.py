
import asyncio

from dotenv import load_dotenv

load_dotenv("streaming_agent/.env")  # adk web does this for you; a script must do it itself

from google.adk.agents.run_config import RunConfig, StreamingMode
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from streaming_agent.agent import root_agent  # <- your existing agent

APP_NAME = "chatbot"
USER_ID = "Abd"

session_service=InMemorySessionService()

runner=Runner(app_name=APP_NAME,agent=root_agent,session_service=session_service)

def create_session(user_id:str):
    "This function createds a new session"

    session=asyncio.run(session_service.create_session(app_name=APP_NAME,user_id=user_id))
    print('New session created')
    return session

def ask(session_id:str,text:str):
    'This function is used ask question form the agent and chat with it'
    message=types.Content(role='user',parts=[types.Part(text=text)])

    for event in runner.run(user_id=USER_ID,session_id=session_id,new_message=message):
        if event.is_final_response():
            print(f'{event.content.parts[0].text}\n')


def ask_stream(session_id:str,text:str):
    'This function is used ask question form the agent and chat with it'
    message=types.Content(role='user',parts=[types.Part(text=text)])
    print(f'User {text}')

    for event in runner.run(user_id=USER_ID,session_id=session_id,new_message=message,run_config=RunConfig(streaming_mode=StreamingMode.SSE)):
        if event.partial and event.content:
            print(event.content.parts[0].text or '',end='',flush=True)
        elif event.get_function_calls():
            print(f'calling {event.get_function_calls()[0].name}....',end='',flush=True)
    print('\n')            



s1=create_session(USER_ID)
ask_stream(s1.id,'hello what is the temperature in islamabad')            
