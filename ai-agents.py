from dotenv import load_dotenv
import os
from openai import OpenAI
from agents import Agent, Runner, function_tool

load_dotenv()
@function_tool
def calculate_total(price:float,tax_rate:float = 0.15)-> float:
    """Calculate the final price including tax"""
    return round(price*(1+tax_rate),2)

MathAgent = Agent(
    name="Math Assistant",
    instructions="Use calculator_too whenever user asks for a price with tax",
    tools=[calculate_total]
)

EnglishAgent = Agent(
    name="English Assistant",
    instructions = "Analyze answer given from Math Assistant and try to explain how the answer is calculated",
    tools=[MathAgent.as_tool(tool_name="mathassistant",tool_description='does math calculations')]
)

res = Runner.run_sync(EnglishAgent,"Explain the final price of R250")
print(res.final_output)