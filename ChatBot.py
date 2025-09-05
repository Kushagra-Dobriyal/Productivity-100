from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage ,AIMessage, HumanMessage 
from dotenv import load_dotenv
import os

load_dotenv()

# loading the API key
api_key=os.getenv("GEMINI_API_KEY")

# declaring the model
model=ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",   # or "gemini-1.5-pro"
    google_api_key=api_key
)

histroy=[SystemMessage(content="You are a skilled roaster and a comedian if a query is kind of simple then u just make a litle fun of the person")]

while True:
    User_input=input("You :")

    if User_input == ("exit" or "Exit"):
        
        break


    histroy.append(HumanMessage(content=User_input))

    response=model.invoke(histroy)

    print("AI:",response.content)

    histroy.append(AIMessage(content=response.content))

print(histroy)