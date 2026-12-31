from dotenv import load_dotenv
import os
from openai import OpenAI
from agents import Agent, Runner, function_tool
from datetime import datetime
from pydantic import BaseModel, Field, field_validator

load_dotenv()

class Response(BaseModel):
    query:str = Field(description= 'Query of the user')
    answer:str = Field(description='answer of the user')
    saved:bool = Field(description='Saved to a textfile or Not')

@function_tool
def save_to_file(query: str, answer: str, filename: str = "queryfrommodel.txt") -> str:
    """Appends the user query and answer to a text file."""
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"Query: {query}\nAnswer: {answer}\n{'-'*40}\n")
    return f"Successfully saved to {filename}"

savefileagent = Agent(
    name='saveagent', instructions ='Save query and answer to textfile using given tool', tools=[save_to_file],)

manager = Agent(name='manager',output_type=Response, instructions='Answer user query and use saveagent to save answer an query to textfile using model schema', tools=[savefileagent.as_tool(tool_name = 'saveagent', tool_description = 'agent that saves answer and query in textfile')])


res = Runner.run_sync(manager,"Who is the most famous musician?")
print(res.final_output)