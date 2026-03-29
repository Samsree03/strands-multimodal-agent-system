import logging
from strands import Agent
from strands.multiagent import GraphBuilder
from strands.models.openai import OpenAIModel
from dotenv import load_dotenv
import os
from strands import Agent
from strands.multiagent import GraphBuilder
from strands.types.content import ContentBlock

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY","ujdfhbjvdfbdf")
azure_endpoint = os.getenv("GPT_BASE_URL","https://ujdfhbjvdfbdf.openai.azure.com/")
api_version = os.getenv("GPT_API_VERSION","2023-05-15")
deployment_name = os.getenv("MODEL_NAME","ujdfhbjvdfbdf")

print("API Key:", api_key)
print("Azure Endpoint:", azure_endpoint)
print("API Version:", api_version)
print("Deployment Name:", deployment_name)

if not azure_endpoint.rstrip("/").endswith("/openai/v1"):
    azure_endpoint = azure_endpoint.rstrip("/") + "/openai/v1/"

if not all([api_key, azure_endpoint, deployment_name]):
    raise ValueError("One or more required Azure environment variables are missing.")

model = OpenAIModel(
    client_args={
        "api_key": api_key,
        "base_url": azure_endpoint,
    },
    model_id=deployment_name,
    params={
        "max_tokens": 100,
        "temperature": 0.5,
    }
)

logging.getLogger("strands.multiagent").setLevel(logging.DEBUG)
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()]
)
print("Invoking agent with Azure OpenAI...")

# ------------------------------- TEXT -----------------------------------------
adder_agent = Agent(model=model,name="adder",system_prompt="You are a calculator. You only output numbers. Given a number, add 10 to it and output only the resulting number.")
creative_agent = Agent(model=model,name="creator",system_prompt="You are a creative agent. Given a number , tell me a story using that number. It should be within 3 lines. You must use the given number.",tools=[])

builder_text = GraphBuilder()

builder_text.add_node(adder_agent, "adder_node")
builder_text.add_node(creative_agent, "creative_node")

builder_text.add_edge("adder_node", "creative_node")

builder_text.set_entry_point("adder_node")
graph_text = builder_text.build()

# ------------------------------- IMAGE -----------------------------------------

image_analyzer = Agent(model=model,system_prompt="You are an image analysis expert...")
summarizer = Agent(model=model,system_prompt="You are a summarization expert...")

builder = GraphBuilder()
builder.add_node(image_analyzer, "image_analyzer")
builder.add_node(summarizer, "summarizer")
builder.add_edge("image_analyzer", "summarizer")
builder.set_entry_point("image_analyzer")

graph = builder.build()

with open("img.png", "rb") as f:
    image_bytes = f.read()

# ---------------------------------------------------------------------------

if __name__ == "__main__":
    while True:
        choice = input("Hello! Please enter the choice of your input (text/image): ")
        if choice.lower()=="text":
            question = input("Input a number for calculation (or type 'exit' to quit): ")
            if question.lower() == 'exit':
                print("-------------------- Byeeeee! --------------------")
                break 
            else:
                print(f"\nStarting calculation with initial number:\n",question)
                result_text = graph_text(question)
                print("\n")
                print("================================ Graph execution results: ================================")
                print(f"Status: {result_text.status}") 
                for node in result_text.execution_order:
                    print(f"Executed: {node.node_id}")

                print(f"Total nodes: {result_text.total_nodes}")
                print(f"Completed nodes: {result_text.completed_nodes}")
                print(f"Failed nodes: {result_text.failed_nodes}")
                print(f"Token usage: {result_text.accumulated_usage}")

                print("==========================================================================================")

                print(f"Execution order: {[node.node_id for node in result_text.execution_order]}")
                print("\n================================  Node Outputs ================================ ")
                for node_name, node_result in result_text.results.items():
                    print(f"\n-------------- Output from {node_name} --------------")
                    if node_result.result:
                        print("Calculated result:",node_result.result)
                    else:
                        print("(No output)")
                    print("--------------------------------------")
                    print("\nCalculation complete.")

        if choice.lower()=="image":
            question = input("Ask a question about the image (or type 'exit' to quit): ")
            if question.lower() == 'exit':
                print("-------------------- Byeeeee! --------------------")
                break

            content_blocks = [
                ContentBlock(text=question),
                ContentBlock(image={"format": "png", "source": {"bytes": image_bytes}}),
            ]

            result = graph(content_blocks)
            print("\n")
            print("================================ Graph execution results: ================================")
            print(f"Status: {result.status}") 
            for node in result.execution_order:
                print(f"Executed: {node.node_id}")

            print(f"Total nodes: {result.total_nodes}")
            print(f"Completed nodes: {result.completed_nodes}")
            print(f"Failed nodes: {result.failed_nodes}")
            print(f"Execution time: {result.execution_time}ms")
            print(f"Token usage: {result.accumulated_usage}")

            print("==========================================================================================")

            print(f"Execution order: {[node.node_id for node in result.execution_order]}")
            print("\n================================  Node Outputs ================================ ")
            print("Dictionart result:",result.results)
            for node_name, node_result in result.results.items():
                print(f"\n--- Output from {node_name} ---")
                if node_result.result:
                    print(node_result.result)
                else:
                    print("(No output)")
                print("--------------------------------------")
            print("================================================================================= ")
            final_output = result.results["summarizer"].result
            print("\nAssistant:", final_output)
            print("-" * 20)

