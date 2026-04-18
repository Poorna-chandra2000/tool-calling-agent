import os
from dotenv import load_dotenv
from google import genai

from fs_tools import read_file, list_files, write_file, search_in_file

# -------------------------
# SETUP
# -------------------------
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# -------------------------
# TOOL FUNCTIONS (DIRECT)
# -------------------------
def tool_read_file(filepath: str):
    return read_file(filepath)

def tool_list_files(directory: str, extension: str = None):
    return list_files(directory, extension)

def tool_write_file(filepath: str, content: str):
    return write_file(filepath, content)

def tool_search_in_file(filepath: str, keyword: str):
    return search_in_file(filepath, keyword)


tools = [
    tool_read_file,
    tool_list_files,
    tool_write_file,
    tool_search_in_file
]

# -------------------------
# AGENT LOOP
# -------------------------
def run_agent(query: str):

    # STEP 1: Always list files
    files = list_files("resumes")

    if not files:
        print("No files found.")
        return

    print("Files found:")
    for f in files:
        print(f["name"])

    # STEP 2: Read all files
    all_content = ""
    for f in files:
        data = read_file(f["path"])
        if data["success"]:
            all_content += f"\n\n--- {f['name']} ---\n"
            all_content += data["content"]

    # STEP 3: Send to Gemini for reasoning
    final_prompt = f"""
You are a resume analyzer.

User request:
{query}

Here are all resumes:

{all_content}

Extract:
- Candidate Name
- Skills
- Experience
- Education
- Projects
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=final_prompt
    )

    print("Final Answer:\n")
    print(response.text)


# -------------------------
# RUN LOOP
# -------------------------
if __name__ == "__main__":
    while True:
        q = input("\nAsk: ")
        run_agent(q)