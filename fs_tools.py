import os
from datetime import datetime
import traceback
from PyPDF2 import PdfReader
import docx


# FILE SYSTEM TOOLS
def read_file(filepath: str):
    try:
        if not os.path.exists(filepath):
            return {"success": False, "error": "File not found"}

        ext = filepath.lower().split('.')[-1]
        content = ""

        if ext == "txt":
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

        elif ext == "pdf":
            reader = PdfReader(filepath)
            for page in reader.pages:
                content += page.extract_text() or ""

        elif ext == "docx":
            doc = docx.Document(filepath)
            content = "\n".join([p.text for p in doc.paragraphs])

        else:
            return {"success": False, "error": "Unsupported file type"}

        return {
            "success": True,
            "content": content[:5000],  # avoid token overflow
            "metadata": {
                "filename": os.path.basename(filepath),
                "size": os.path.getsize(filepath),
                "modified": datetime.fromtimestamp(os.path.getmtime(filepath)).isoformat()
            }
        }

    except Exception as e:
        return {"success": False, "error": str(e), "trace": traceback.format_exc()}


# List files in a directory with optional extension filter
def list_files(directory: str, extension: str = None):
    try:
        if not os.path.exists(directory):
            return []

        files = []
        for f in os.listdir(directory):
            path = os.path.join(directory, f)

            if os.path.isfile(path):
                if extension and not f.endswith(extension):
                    continue

                files.append({
                    "name": f,
                    "path": path,
                    "size": os.path.getsize(path),
                    "modified": datetime.fromtimestamp(os.path.getmtime(path)).isoformat()
                })

        return files

    except Exception as e:
        return [{"error": str(e)}]

# Write content to a file, creating directories if needed
def write_file(filepath: str, content: str):
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return {"success": True}

    except Exception as e:
        return {"success": False, "error": str(e)}

# Search for a keyword in a file and return matching lines
def search_in_file(filepath: str, keyword: str):
    data = read_file(filepath)

    if not data["success"]:
        return data

    content = data["content"]
    lines = content.split("\n")

    matches = []
    for i, line in enumerate(lines):
        if keyword.lower() in line.lower():
            matches.append({
                "line": i + 1,
                "text": line
            })

    return {
        "success": True,
        "matches": matches,
        "total": len(matches)
    }