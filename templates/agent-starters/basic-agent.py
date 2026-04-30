"""
Basic Claude agent with tool use — starter template.
Extend by adding more tools to the `tools` list and handling them in `process_tool_call`.
"""

import anthropic
import json

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-6"

# --- Define your tools ---
tools = [
    {
        "name": "search_web",
        "description": "Search the web for current information on a topic.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "save_note",
        "description": "Save a note to memory for later reference.",
        "input_schema": {
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "The note content to save"}
            },
            "required": ["content"]
        }
    }
]

memory = []  # Simple in-memory store

def process_tool_call(tool_name: str, tool_input: dict) -> str:
    """Handle tool calls. Replace stubs with real implementations."""
    if tool_name == "search_web":
        # Replace with real search API (e.g., Tavily, Brave)
        return f"[Search results for '{tool_input['query']}': stub — integrate a real search API here]"

    elif tool_name == "save_note":
        memory.append(tool_input["content"])
        return f"Note saved. Total notes: {len(memory)}"

    return f"Unknown tool: {tool_name}"


def run_agent(user_message: str, system_prompt: str = "You are a helpful assistant.") -> str:
    """Run an agentic loop until the model stops calling tools."""
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=system_prompt,
            tools=tools,
            messages=messages,
        )

        # Append assistant's response
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            # Extract final text response
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return ""

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = process_tool_call(block.name, block.input)
                    print(f"[Tool] {block.name}({json.dumps(block.input)}) → {result[:80]}...")
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    result = run_agent("Research the latest news on AI agents and save a summary note.")
    print("\n--- Agent Response ---")
    print(result)
    print("\n--- Memory ---")
    for i, note in enumerate(memory, 1):
        print(f"{i}. {note}")
