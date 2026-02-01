import yaml

def load_expected_texts(file_path="data/expected_texts.yaml"):
    with open(file_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)