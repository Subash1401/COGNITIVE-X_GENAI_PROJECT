from core.llm import generate
from agent.tools import safe_calculate, search_documents

def run_agent(question, context=''):
    # Lightweight tool-selection loop, not an unrestricted autonomous agent.
    if question.lower().startswith('calculate:'):
        expr=question.split(':',1)[1].strip()
        try:return f"Result: {safe_calculate(expr)}"
        except Exception as e:return f"Calculation error: {e}"
    if any(x in question.lower() for x in ['search my documents','find in documents','search documents']):
        rows=search_documents(question)
        context='\n'.join(r['text'] for r in rows)
    prompt=f"Answer the question using the available evidence when useful.\nQuestion: {question}\nEvidence: {context or 'None'}\nIf evidence is insufficient, say so."
    return generate(prompt)
