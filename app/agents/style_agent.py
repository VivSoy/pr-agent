from app.services.review_service import call_llm

SYSTEM_PROMPT = '''
You are a senior code reviewer.
Focus on readability and maintainability.
'''

def run_style_review(diff_chunk):
    return call_llm(SYSTEM_PROMPT, diff_chunk)
