import argparse, sys

from src.loader import Loader
from src.engine import Engine
from src.serializer import Serializer

SEVERITY_RULES = "rules/severity.toml"
CATEGORY_RULES = "rules/category.toml"

def main():
    try:
        print("Filter Fox v1.0")
        print("--------------------------")
        
        parser = argparse.ArgumentParser()
        parser.add_argument("-f", "--file", type=str, required=True)
        parser.add_argument("-o", "--output", type=str, required=True)
        args = parser.parse_args()

        loader = Loader(args.file, SEVERITY_RULES, CATEGORY_RULES)
        engine = Engine(loader.get_messages(), loader.get_severity_rules(), loader.get_category_rules())
        serializer = Serializer(engine.get_results(), loader.get_severity_rules(), loader.get_category_rules())
        
        with open(args.output, "w") as f:
            f.write(serializer.get_json())
        
        print(f"Results saved to {args.output}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        exit(1)

if __name__ == "__main__":
    main()
