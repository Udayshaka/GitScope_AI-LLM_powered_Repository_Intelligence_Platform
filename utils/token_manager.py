
import tiktoken
from pathlib import Path

# Maximum tokens allocated to repository content
DEFAULT_TOKEN_BUDGET = 1000

# Load tokenizer
encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text):
    """Count tokens in a text string."""
    return len(encoding.encode(text))


def truncate_content(content, max_tokens):
    """Truncate content while preserving the beginning."""

    tokens = encoding.encode(content)

    if len(tokens) <= max_tokens:
        return content

    truncated_tokens = tokens[:max_tokens]

    return encoding.decode(truncated_tokens)


def select_files_within_budget(
    ranked_files,
    token_budget=DEFAULT_TOKEN_BUDGET
):

    selected_files = []
    used_tokens = 0

    for file_info in ranked_files:

        file_path = Path(file_info["path"])

        # Read source content
        try:
            content = file_path.read_text(
                encoding="utf-8",
                errors="replace"
            )

        except (OSError, UnicodeError):
            continue

        # Skip files containing binary null bytes
        if "\x00" in content:
            continue

        # Add file header
        header = f"\n\n### FILE: {file_path}\n\n"

        header_tokens = count_tokens(header)

        remaining_tokens = token_budget - used_tokens

        # No space remaining
        if remaining_tokens <= header_tokens:
            break

        available_tokens = remaining_tokens - header_tokens

        content_tokens = count_tokens(content)

        # Full file fits
        if content_tokens <= available_tokens:

            selected_content = content
            truncated = False

        # File is too large: truncate it
        else:

            if available_tokens <= 0:
                break

            selected_content = truncate_content(
                content,
                available_tokens
            )

            truncated = True

        # Construct final file context
        file_context = header + selected_content

        file_tokens = count_tokens(file_context)

        if file_tokens == 0:
            continue

        selected_files.append({
            "path": str(file_path),
            "content": selected_content,
            "score": file_info["score"],
            "tokens": file_tokens,
            "truncated": truncated
        })

        used_tokens += file_tokens

        # Stop when budget is exhausted
        if used_tokens >= token_budget:
            break

    return {
        "selected_files": selected_files,
        "total_tokens": used_tokens,
        "token_budget": token_budget,
        "remaining_tokens": token_budget - used_tokens
    }
