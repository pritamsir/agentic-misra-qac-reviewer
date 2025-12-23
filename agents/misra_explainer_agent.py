from openai import OpenAI

client = OpenAI()

def explain_misra_violations(violations):
    prompt = f"""
You are an automotive functional safety expert.

Explain the following MISRA C violations:

{violations}

For each violation:
1. Purpose of the rule
2. Safety risk if violated
3. Recommended fix

Be concise and safety-focused.
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return response.choices[0].message.content
