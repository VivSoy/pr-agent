from app.services.review_service import call_llm

SYSTEM_PROMPT = '''
You are a testing expert.
Generate missing test cases and edge cases.
'''

def run_test_review(diff_chunk):
    return call_llm(SYSTEM_PROMPT, diff_chunk)
