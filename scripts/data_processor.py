import pandas as pd
import json

def save_to_csv(data, file_path):
    """Save data to a CSV file."""
    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False)
    print(f"Data saved to {file_path}")


def save_to_json(data, file_path):
    """Save data to a JSON file."""
    with open(file_path, 'w') as json_file:
        json.dump(data, json_file, indent=4)
    print(f"Data saved to {file_path}")

# Example usage:
if __name__ == '__main__':
    sample_data = [{'name': 'Alice', 'age': 30}, {'name': 'Bob', 'age': 25}]
    save_to_csv(sample_data, 'output.csv')
    save_to_json(sample_data, 'output.json')
