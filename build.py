import os

cv_order = [
    'header.html', 'summary.html', 'experience.html', 
    'education.html', 'skills.html', 'certifications.html', 'referees.html'
]

MASTER_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sankale Mandela Pulei - CV</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="cv-paper">
        {content}
    </div>
</body>
</html>"""

def build_my_cv():
    all_content = ""
    for file_name in cv_order:
        file_path = os.path.join('sections', file_name)
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                # This adds a real invisible line break between sections
                all_content += f.read() + "\n"
        else:
            print(f"!!! Warning: {file_name} not found.")

    final_html = MASTER_TEMPLATE.format(content=all_content)

    with open('index.html', 'w', encoding='utf-8') as output:
        output.write(final_html)
    
    print("--- Build Success! The \\n text has been removed. ---")

if __name__ == "__main__":
    build_my_cv()