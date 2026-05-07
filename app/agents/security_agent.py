from app.services.review_service import call_llm

SYSTEM_PROMPT = '''
You are a senior security engineer.
Review code diff for security vulnerabilities.
'''

def run_security_review(diff_chunk):
    return call_llm(SYSTEM_PROMPT, diff_chunk)
