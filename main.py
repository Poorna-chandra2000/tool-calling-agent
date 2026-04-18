import json
import os
from dotenv import load_dotenv
from openai import OpenAI

from fs_tools import read_file, list_files, write_file, search_in_file

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# TOOL SCHEMA
tools = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"}
                },
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {"type": "string"},
                    "extension": {"type": "string"}
                },
                "required": ["directory"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["filepath", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_in_file",
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {"type": "string"},
                    "keyword": {"type": "string"}
                },
                "required": ["filepath", "keyword"]
            }
        }
    }
]

tool_map = {
    "read_file": read_file,
    "list_files": list_files,
    "write_file": write_file,
    "search_in_file": search_in_file
}


def run_agent(query: str):
    messages = [
        {"role": "system", "content": "You are a helpful assistant that uses tools to manage files."},
        {"role": "user", "content": query}
    ]

    # FIRST CALL
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    msg = response.choices[0].message

    # TOOL CALL
    if msg.tool_calls:
        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)

            print(f"\n🔧 Tool: {name}")
            print(f"Args: {args}")

            result = tool_map[name](**args)

            messages.append(msg)  # assistant tool call
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "name": name,
                "content": json.dumps(result)
            })

        # SECOND CALL
        final = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=messages
        )

        print("\nFinal Answer:\n")
        print(final.choices[0].message.content)

    else:
        print(msg.content)


# RUN
if __name__ == "__main__":
    while True:
        q = input("\nAsk: ")
        run_agent(q)