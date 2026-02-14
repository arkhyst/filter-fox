# How to set rules

Rules are set in the `rules/` directory.
Severity rules define HOW important the message is. They can be defined in `rules/severity.toml`.
Category rules define WHAT the message is about. They can be defined in `rules/category.toml`.

## Parameters
- `name`: Rule name
- `priority`: Rule priority inside parent rule (Severity > Category).
- `keywords`: List of keywords (whole-word match, not case-sensitive)
- `keywords_sensitive`: List of case-sensitive keywords (whole-word match, case-sensitive)
- `keywords_substring`: List of substrings (not case-sensitive)

## How priority is calculated

Severity priority is used as a base priority, and category priority only is used for ordering messages with the same severity.

## Example
```toml
[[severity]]
name = "urgent"
priority = 1
keywords = ["is very urgent"]
keywords_sensitive = ["URGENT", "EMERGENCY"]
keywords_substring = ["critic"]

[[severity]]
name = "high"
priority = 2
keywords = ["failed", "error", "rejected", "denied", "cannot"]
keywords_sensitive = []
keywords_substring = []
```

```toml
[[category]]
name = "payment"
priority = 3
keywords = []
keywords_sensitive = []
keywords_substring = ["pay"]
```

In this example, the message "payment failed" will be classified as "high" severity and "payment" category.
