from dotenv import load_dotenv
import os
from openai import OpenAI
from agents import Agent, Runner, function_tool
from datetime import datetime

load_dotenv()

@function_tool
def calculate_total(price:float,tax_rate:float = 0.15)-> float:
    """Calculate the final price including tax"""
    return round(price*(1+tax_rate),2)


@function_tool
def save_to_file(query:str,answer:str, filename:str="queries.txt") -> str:
    """Save a user query and answer to a text file with a timestamp"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename,"a",encoding='utf-8') as f:
        f.write(f"[{timestamp}] {query}\n {answer}")

    return f"Successfully saved to {filename}"


filesaveagent = Agent(name='SaveFileAssistant',instructions="Use the save_to_file tool and save to file user query and answer", tools=[save_to_file])

manager = Agent(name='manager', instructions='Use the filesaver tool to save the user query and answer to a textfile', tools=[filesaveagent.as_tool(tool_name='filesaver', tool_description='Saves user query and answer to file')])

print("What is the qeury to be saved ?")
inputstatement = input()

res = Runner.run_sync(manager,inputstatement)

print(res.final_output)
