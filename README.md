# LLM File Assistant with OpenAI Tool Calling

## Overview

This project implements a file management assistant powered by a Large Language Model (LLM) with tool/function calling capabilities. The assistant can read, search, list, and write files by dynamically selecting and executing appropriate tools based on user queries.

The system demonstrates practical usage of LLM tool calling, structured interfaces, and file system automation, making it suitable for backend and AI engineering use cases.

---

## Features

* Read files in multiple formats:

  * TXT
  * PDF
  * DOCX
* List files in a directory with metadata
* Search for keywords within files (case-insensitive)
* Write content to files and create directories automatically
* OpenAI-based tool calling for dynamic task execution
* Structured responses with metadata and error handling

---

## Project Structure

```
project/
│── fs_tools.py                # Core file system tools
│── main.py     # OpenAI LLM integration
│── requirements.txt          # Dependencies
│── .env                      # API key configuration
│── resumes/                  # Sample resume files
```

---

## Installation

### 1. Clone the repository

```
git clone <your-repo-url>
cd project
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

## Environment Setup

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_api_key_here
```

---

## Usage

Run the assistant:

```
python main.py   
```

You can then interact with the assistant via terminal input.

---

## Example Queries

* Read all files in resumes
* Find resumes mentioning Python
* List all PDF files in resumes
* Search for Java in resumes/resume_anna.txt
* Create a summary file for resumes/resume_john.txt

---

## Core Components

### 1. File System Tools (`fs_tools.py`)

#### read_file(filepath: str)

Reads TXT, PDF, or DOCX files and extracts content along with metadata such as file size and modification date.

#### list_files(directory: str, extension: str = None)

Lists files in a directory with optional filtering by file extension. Returns file metadata.

#### write_file(filepath: str, content: str)

Writes content to a file and creates directories if they do not exist.

#### search_in_file(filepath: str, keyword: str)

Searches for a keyword in a file and returns matching lines with line numbers.

---

### 2. LLM Integration (`llm_file_assistant.py`)

* Uses OpenAI Chat Completions API
* Defines tools using structured JSON schema
* Allows the LLM to decide which tool to call
* Executes tool calls and returns results to the model
* Supports multi-step reasoning (tool call → result → final response)

---

## How Tool Calling Works

1. User submits a query
2. The LLM analyzes the request
3. The model selects an appropriate tool
4. The system executes the tool in Python
5. The result is returned to the LLM
6. The LLM generates the final response

---

## Dependencies

* openai
* python-dotenv
* PyPDF2
* python-docx

---

## Error Handling

* File not found errors are handled gracefully
* Unsupported file formats are reported
* Exceptions include trace information for debugging

---

## Limitations

* File reading content is truncated to avoid token limits
* LLM output may vary due to non-deterministic behavior
* Requires properly structured file paths for best results

---

## Future Improvements

* Add semantic search using embeddings and vector databases
* Implement document chunking for large files
* Add streaming responses
* Support additional file formats
* Build a web interface using FastAPI or React
* Add conversation memory

---

## Demo Instructions

1. Start the application
2. Enter queries in the terminal
3. Observe tool calls printed in the console
4. Verify output and generated files

---

## License

This project is for educational and demonstration purposes.
