import re
import json
from collections import defaultdict

def parse_errors(file_path, output_path="error_summary.json"):
    regex = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}):\d{2}:\d{2} - ERROR - (.*)") # Regex to capture hour and error message

    error = defaultdict(list)

    with open(file_path, 'r') as file:
        for line in file:
            match = regex.match(line)
            if match:
                hours, message = match.groups()
                error[hours].append(message)
        with open(output_path, 'w') as output_file:
            json.dump(error, output_file, indent=4) # Write the errors to a JSON file

#Call my function to parse the log file
parse_errors("system.log") 