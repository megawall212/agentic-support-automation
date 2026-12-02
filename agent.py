# all the libs

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import search_tickets
from tools import get_student_tickets
from tools import search_by_keyword
from tools import count_tickets

# load the API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# tools/functions available to the agent
available_tools = [
    search_tickets,
    get_student_tickets,
    search_by_keyword,
    count_tickets
]

# print("Agent is ready!")
# print("Number of tools:", len(available_tools))



# ask gemini a question
def ask_agent(question):
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            tools=available_tools,
            system_instruction=(
                "You are a virtual IT support assistant at UF. "
                "Now use the available tools to answer questions "
                "about sample support tickets. "
                "Never make up ticket information."
            )
        )
    )

    response = chat.send_message(question)

    return response.text


# Test the agent
if __name__ == "__main__":
    question = (
        "Find the most common IT issue. "
        "Then look up the tickets in that category "
        "and suggest what UF IT should investigate."
    )

    print(ask_agent(question))