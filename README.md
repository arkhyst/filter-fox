# Filter Fox

Filter Fox is a message classification engine that categorizes messages by severity using configurable TOML rules.

## Requirements

### System Requirements
- **Python**: >= 3.11
- **Operating System**: Windows, macOS, or Linux

## Usage

### Basic Usage

Run the engine with an input JSON file:

```bash
python filter_fox.py -f <input_file> -o <output_file>
```

**Example:**
```bash
python filter_fox.py -f data/input/example.json -o data/output/result.json
```

### Input JSON Format

```json
{
  "messages": [
    "User cannot login after password reset",
    "CRITICAL: System outage in EU region",
    "Payment failed: credit card rejected"
  ]
}
```

## Testing

Run the test suite to verify installation:

```bash
python -m unittest discover tests -v
```

**Expected output:** All 21 tests should pass
- 7 Loader tests
- 7 Engine tests
- 7 Serializer tests

## Troubleshooting

#### No module named 'tomllib'
- **Solution:** Upgrade to Python 3.11 or higher
  ```bash
  python --version  
  ```

#### ValueError: Invalid format
- **Cause:** Input JSON doesn't match required structure
- **Solution:** Ensure JSON has `{"messages": [...]}`format with array of strings

#### No messages classified / all "unknown"
- **Cause:** Keywords in rule files don't match message content
- **Solution:** Update `rules/severity.toml` and `rules/category.toml` with relevant keywords