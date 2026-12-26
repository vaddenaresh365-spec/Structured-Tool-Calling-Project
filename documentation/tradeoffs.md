# Trade-offs
- **Pydantic:** chosen for readable strict input validation; manual checks would require more repetitive code.
- **Allow-listed registry:** only named Python functions can run; arbitrary model-generated code is never executed.
- **JSON Lines logging:** easy to inspect locally; production systems should use a centralized, access-controlled log store.
- **Offline fallback:** lets reviewers run the program without API credentials, but it is less flexible than LLM-based selection.
- **Local summarizer:** avoids requiring a second model call, but produces a basic extractive summary rather than a rich AI summary.
