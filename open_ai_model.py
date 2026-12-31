from dotenv import load_dotenv
import os
from openai import OpenAI
from agents import Agent, Runner, function_tool

#loads vars from env to os
load_dotenv()
with open('instructions.txt','r',encoding='utf-8') as f:
    instructions = f.read()
client = OpenAI()
@function_tool
def calculate_total(price:float,tax_rate:float = 0.15)-> float:
    """Calculate the final price including tax"""
    return round(price*(1+tax_rate),2)

agent = Agent(
    name="Math Assistant",
    instructions="Use calculator_too whenever user asks for a price with tax",
    tools=[calculate_total]
)
result = Runner.run_sync(agent,"What is the total of R250?")
print(result.final_output)
translator = Agent(name="Translator",instructions="Translate input into Zulu")
manager= Agent(name="Manager",instructions="Delegate translations to the tool",tools=[translator.as_tool(tool_name="translate",tool_description='Translates text')],)
res = Runner.run_sync(manager,"Say hello in Zulu")
print(res.final_output)

response = client.responses.create(
    model="gpt-6.3-astra",
     input=[
        {"role": "developer", "content": instructions},#messages provided by developer takes priority
        {"role": "user", "content": "How would I declare a variable for a last name?"},#messages from user
    ],
    tools=[{'type':'web_search'}]
)



print(response.output_text)