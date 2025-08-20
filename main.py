
from agents import Agent,Runner,AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig
from dotenv import load_dotenv
from openai.types.responses import ResponseTextDeltaEvent
import os
import asyncio
load_dotenv()
print("All environment variables:", dict(os.environ))
api_key= os.getenv("GEMINI_API_KEY")
if not api_key:
  raise ValueError("api key is not saved")



client= AsyncOpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model= OpenAIChatCompletionsModel(
    model= "gemini-1.5-flash",
    openai_client=client,
)
config= RunConfig(
    model=model,
    model_provider=client,
    tracing_disabled=True

)

agent = Agent(
    name="my_agent",
    instructions="you are a helpfull assistant",
    model=model
)
    

async def main():
    result= Runner.run_streamed (agent, "what is next.js", run_config=config)
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
         #print(event.data.delta, end="")
         continue
        #whenever a new agent will update , this evem]nt would rise up.
        if event.type == "agent_updated_stream_event":
           #print(event.new_agent.name)
           continue
        if event.type == "run_item_stream_event":
           if event.item.type == "message_output_item":
              print(event.item.raw_item.content[0].text)

#print(result.final.output)
if __name__ == "__main__":
    asyncio.run(main())

