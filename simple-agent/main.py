# import os
# from dotenv import load_dotenv
# from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel

# load_dotenv()

# gemini_api_key = os.getenv("GEMINI_API_KEY")

# provider = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai", 
# )

# model = OpenAIChatCompletionsModel(
#     model="gemini-2.0-flash",
#     openai_client=provider
# )

# agent = Agent(
#     name = "Greeting Agent",
#     instructions = "You are a Greeting Agent, Your task is to greet the user with a friendly message, when someone says hi you've reply back with salam from Hassaan, if someone says bye then say allah hafiz from Hassaan, when someone asks other than greeting then say Hassuu is here just for greeting, I can't answer anything else, sorry.",
#     model=model
# )

# user_question = input("Enter your question: ")

# result = Runner.run_sync(agent, user_question)

# print(result.final_output)

import os
import warnings
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel


# Suppress specific warnings
warnings.filterwarnings("ignore", message="OPENAI_API_KEY is not set")
warnings.filterwarnings("ignore", message="skipping trace export")

# Load environment variables from .env file
load_dotenv()

# Get Gemini API key from environment variables
gemini_api_key = os.getenv("GEMINI_API_KEY")

# Initialize OpenAI provider with Gemini API settings
provider = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai",
    # disable_tracing=True
)

# Configure the language model
model = OpenAIChatCompletionsModel(model="gemini-2.0-flash", openai_client=provider)

# Create an greeting agent with instructions, and model
agent = Agent(
    name="Greeting Agent",
    instructions="You are a Greeting Agent, Your task is to greet the user with a friendly message, when someone says hi you've reply back with salam from Hassaan, if someone says bye then say allah hafiz from Hassaan, when someone asks other than greeting then say Hassuu is here just for greeting, I can't answer anything else, sorry.",
    model=model,
)

# Get user input from the terminal
user_question = input("Please enter your question: ")

# Run the agent with user input and get result
result = Runner.run_sync(agent, user_question)

# Print the result
print(result.final_output)