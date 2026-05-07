from app.agents.security_agent import run_security_review
from app.agents.style_agent import run_style_review
from app.agents.test_agent import run_test_review
from app.services.diff_parser import chunk_diff

def run_full_review(diff_text):
    chunks = chunk_diff(diff_text)

    final_review = []

    for chunk in chunks:
        security = run_security_review(chunk)
        style = run_style_review(chunk)
        tests = run_test_review(chunk)

        final_review.append(f'''
# Security Review
{security}

# Style Review
{style}

# Test Review
{tests}
''')

    return "\n".join(final_review)
