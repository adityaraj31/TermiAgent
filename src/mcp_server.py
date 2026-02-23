from fastmcp import FastMCP
import subprocess
import os
from typing import List, Optional

# Initialize FastMCP server
mcp = FastMCP("TermiAgent")

@mcp.tool()
def create_workspace_item(path: str, is_dir: bool = False, content: Optional[str] = None) -> str:
    """Creates a file or folder in the workspace.
    
    Args:
        path: The relative path to create.
        is_dir: Whether to create a directory.
        content: Content for the file (only used if is_dir is False).
    """
    try:
        if is_dir:
            os.makedirs(path, exist_ok=True)
            return f"Directory created: {path}"
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(content or "")
            return f"File created: {path}"
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def run_terminal_command(command: str) -> str:
    """Runs a shell command and returns the output.
    
    Args:
        command: The shell command to execute.
    """
    try:
        # Using shell=True carefully for complex commands
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30 # Safety timeout
        )
        output = result.stdout
        if result.stderr:
            output += f"\nErrors:\n{result.stderr}"
        return output or "Command executed successfully (no output)."
    except subprocess.TimeoutExpired:
        return "Error: Command timed out after 30 seconds."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def list_dir(path: str = ".") -> str:
    """Lists the contents of a directory.
    
    Args:
        path: The path to list.
    """
    try:
        items = os.listdir(path)
        return "\n".join(items) if items else "Directory is empty."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def read_file(path: str) -> str:
    """Reads the content of a file.
    
    Args:
        path: The path to the file.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    mcp.run()
