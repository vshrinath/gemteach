import os
import csv
import re

def generate_csv():
    templates_dir = "/Users/shri/proto-space/gemteach/templates"
    output_file = "/Users/shri/proto-space/gemteach/prompts_export.csv"
    
    board_mapping = {
        "cbse": "CBSE",
        "icse": "ICSE",
        "igcse": "IGCSE",
        "karnataka-state": "Karnataka State Board"
    }

    common_description = "Enter any Grade topic for a classroom-ready explanation. Use /help for all commands like /quiz, /101, /practice. You can combine commands (ex: /101 /examples)."

    data = []

    # Get all markdown files in the templates directory
    files = [f for f in os.listdir(templates_dir) if f.endswith(".md") and f != "teaching-prompt.md"]
    
    # Sort files naturally (optional but helpful)
    files.sort()

    for filename in files:
        # Match pattern: <board>-<grade>.md
        match = re.match(r"(.+)-(\d+)\.md", filename)
        if match:
            board_slug = match.group(1)
            grade = match.group(2)
            
            board_name = board_mapping.get(board_slug, board_slug.replace("-", " ").title())
            prompt_name = f"TeacherAssist Grade {grade} ({board_name})"
            
            file_path = os.path.join(templates_dir, filename)
            with open(file_path, 'r', encoding='utf-8') as f:
                prompt_content = f.read()
            
            data.append({
                "Board": board_name,
                "Grade": grade,
                "Prompt Name": prompt_name,
                "Description": common_description,
                "Prompt": prompt_content
            })

    # Write to CSV
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["Board", "Grade", "Prompt Name", "Description", "Prompt"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for row in data:
            writer.writerow(row)

    print(f"Successfully generated {output_file} with {len(data)} prompts.")

if __name__ == "__main__":
    generate_csv()
