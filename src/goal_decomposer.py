import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def decompose_goal(goal: str) -> list:
    if not openai:
        print("OpenAI not installed. Cannot decompose goal.")
        return []
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY not set. Cannot decompose goal.")
        return []

    openai.api_key = api_key
    
    prompt = f"""You are the Planning Module of an autonomous AI agent.
The user has provided the following high-level goal:
"{goal}"

Your task is to break this goal down into a logical, sequential list of actionable sub-tasks.
You MUST output ONLY a valid JSON array of objects. Do not include markdown formatting or any other text.
Each object must have two fields:
- "step_number": integer
- "description": string (the actionable task)

Example Output:
[
  {{"step_number": 1, "description": "Parse CLI arguments for input file path."}},
  {{"step_number": 2, "description": "Read the contents of the specified input file."}}
]
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a precise task planning agent that outputs only JSON."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300
        )
        
        response_text = completion.choices[0].message.content.strip()
        
        # Strip potential markdown formatting if the LLM disobeys slightly
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
            
        tasks = json.loads(response_text)
        return tasks
    except json.JSONDecodeError as e:
        print(f"Error decoding LLM output as JSON: {e}")
        return []
    except Exception as e:
        print(f"AI Error: {str(e)}")
        return []

def main():
    parser = argparse.ArgumentParser(description="Autonomous Task Solver - Planning Phase")
    parser.add_argument("--goal", type=str, required=True, help="The high-level goal to decompose")
    args = parser.parse_args()

    print(f"[*] Analyzing Goal: '{args.goal}'")
    print("[*] Requesting task decomposition from AI...")
    
    tasks = decompose_goal(args.goal)
    
    if not tasks:
        print("[-] Failed to generate a plan.")
        sys.exit(1)
        
    print("\n--- Decomposed Execution Plan ---")
    for task in tasks:
        step = task.get('step_number', '?')
        desc = task.get('description', 'Unknown task')
        print(f"[{step}] {desc}")

if __name__ == "__main__":
    main()
