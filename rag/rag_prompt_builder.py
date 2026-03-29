from query import query_code

def build_prompt(user_input):
    context = query_code(user_input)

    prompt = f"""
You are working on an existing production system.

PROJECT CONTEXT:
{context}

USER TASK:
{user_input}

INSTRUCTIONS:
- Use existing patterns from the code
- Do NOT invent architecture
- Keep code consistent with project
"""

    return prompt
