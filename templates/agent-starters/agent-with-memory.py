"""
Claude agent with persistent memory using a JSON file.
Memory persists across runs. Agent can read and write its own memory.
"""

import anthropic
import json
import os
from datetime import datetime

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-6"
MEMORY_FILE = "agent_memory.json"


def load_memory() -> dict:
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE) as f:
            return json.load(f)
    return {"notes": [], "facts": {}, "history": []}


def save_memory(memory: dict):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)


memory = load_memory()

tools = [
    {
        "name": "remember_fact",
        "description": "Store a key fact for future reference.",
        "input_schema": {
            "type": "object",
            "properties": {
                "key": {"type": "string", "description": "Short label for the fact"},
                "value": {"type": "string", "description": "The fact to remember"}
            },
            "required": ["key", "value"]
        }
    },
    {
        "name": "recall_facts",
        "description": "Retrieve all stored facts from memory.",
        "input_schema": {"type": "object", "properties": {}}
    },
    {
        "name": "add_note",
        "description": "Add a timestamped note to memory.",
        "input_schema": {
            "type": "object",
            "properties": {
                "note": {"type": "string", "description": "The note content"}
            },
            "required": ["note"]
        }
    },
    {
        "name": "get_notes",
        "description": "Retrieve all notes from memory.",
        "input_schema": {"type": "object", "properties": {}}
    }
]


def process_tool_call(tool_name: str, tool_input: dict) -> str:
    global memory

    if tool_name == "remember_fact":
        memory["facts"][tool_input["key"]] = tool_input["value"]
        save_memory(memory)
        return f"Stored: {tool_input['key']} = {tool_input['value']}"

    elif tool_name == "recall_facts":
        if not memory["facts"]:
            return "No facts stored yet."
        return json.dumps(memory["facts"], indent=2)

    elif tool_name == "add_note":
        entry = {"timestamp": datetime.now().isoformat(), "note": tool_input["note"]}
        memory["notes"].append(entry)
        save_memory(memory)
        return f"Note saved at {entry['timestamp']}"

    elif tool_name == "get_notes":
        if not memory["notes"]:
            return "No notes yet."
        return "\n".join(f"[{n['timestamp']}] {n['note']}" for n in memory["notes"])

    return f"Unknown tool: {tool_name}"


def build_system_prompt() -> str:
    facts_summary = json.dumps(memory["facts"]) if memory["facts"] else "none"
    recent_notes = memory["notes"][-3:] if memory["notes"] else []
    notes_summary = "; ".join(n["note"] for n in recent_notes) or "none"

    return f"""You are a persistent AI assistant with memory.

Current memory snapshot:
- Stored facts: {facts_summary}
- Recent notes: {notes_summary}

Use your memory tools to store and retrieve information across conversations.
"""


def run_agent(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]

    # Log to history
    memory["history"].append({"role": "user", "content": user_message, "ts": datetime.now().isoformat()})
    save_memory(memory)

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=build_system_prompt(),
            tools=tools,
            messages=messages,
        )

        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return ""

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = process_tool_call(block.name, block.input)
                    print(f"[Memory] {block.name} → {result[:60]}")
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })
            messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    print("Agent with persistent memory. Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            break
        if not user_input:
            continue
        response = run_agent(user_input)
        print(f"\nAgent: {response}\n")
