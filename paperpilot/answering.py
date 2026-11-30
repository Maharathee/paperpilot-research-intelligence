def build_grounded_answer(question: str, results: list[dict]) -> str:
    """Format retrieved passages as evidence with explicit page citations."""
    if not results:
        return 'No relevant passages found. Try rephrasing the question or uploading another paper.'
 lines = [f'Evidence retrieved for: {question}', '']
    for hit in results[:5]:
 chunk = hit['chunk']
 excerpt = chunk.text[:650] + ('…' if len(chunk.text) > 650 else '')
 lines.append(f'- {excerpt} [{chunk.document}, page {chunk.page_number}]')
 lines += ['', 'This is retrieved evidence, not a verified synthesized conclusion. Check cited pages before academic use.']
    return '\n'.join(lines)
