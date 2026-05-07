from typing import List

def chunk_diff(diff_text: str, max_chunk_size=4000) -> List[str]:
    chunks = []
    current = ""

    for line in diff_text.splitlines():
        if len(current) + len(line) > max_chunk_size:
            chunks.append(current)
            current = ""

        current += line + "\n"

    if current:
        chunks.append(current)

    return chunks
