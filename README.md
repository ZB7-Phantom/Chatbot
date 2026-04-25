Refactor response system to support case-insensitive multi-keyword pattern matching

- Replace single-keyword dictionary with pattern-based system using list of tuples

- Each pattern now contains a list of keywords and corresponding responses

- Implement case-insensitive matching: convert user input to lowercase for all comparisons

- Support multi-keyword patterns for more nuanced bot responses

- Use 'any()' to check if pattern keywords appear anywhere in the message

- Add comprehensive default fallback response for unmatched inputs

- Improve code readability and maintainability for future pattern additions