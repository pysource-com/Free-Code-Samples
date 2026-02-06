import re
import html

html_path = r"C:/Users/pinoloufficio/Downloads/pysource_blog_source_codes.html"

try:
    with open(html_path, "r", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError:
    print(f"File not found at {html_path}")
    exit(1)

# Regex to find table rows with post and code links
# structure: <tr> <td><a href="post_url">Title</a></td> <td><a href="code_url">Code</a></td> </tr>
# allowing for attributes in <a> and whitespace

pattern = re.compile(r'<tr>\s*<td><a href="([^"]+)"[^>]*>(.*?)</a></td>\s*<td><a href="([^"]+)"[^>]*>Code</a></td>\s*</tr>', re.DOTALL | re.IGNORECASE)

matches = pattern.findall(content)

print(f"Found {len(matches)} posts.\n")

readme_content = ""

# Header / Promotion
readme_content += "# \U0001F680 Join the AI Vision Academy\n\n"
readme_content += "Learn to build professional computer vision solutions. Join the community at [AI Vision Academy](https://pysource.com/ai-vision-academy/).\n\n"
readme_content += "---\n\n"

# Introduction
readme_content += "# Free Code Samples\n\n"
readme_content += "This repository contains free sample source codes from the [Pysource blog](https://pysource.com/).\n\n"
readme_content += "**Disclaimer:** These are free sample source codes. They come with no warranty, they are just samples, take them as is.\n\n"

# Table of contents
readme_content += "## List of Posts and Source Codes\n\n"
readme_content += "| # | Post Title | Source Code |\n"
readme_content += "|---|---|---|\n"

for i, match in enumerate(matches):
    post_url = match[0]
    title = match[1].strip()
    code_url = match[2]

    # Unescape HTML entities
    post_url = html.unescape(post_url)
    title = html.unescape(title)
    code_url = html.unescape(code_url)

    # escapte pipes in title just in case
    title = title.replace("|", "-")

    readme_content += f"| {i+1} | [{title}]({post_url}) | [Download Code]({code_url}) |\n"

readme_content += "\n---\n\n"

# Footer / Promotion
readme_content += "# \U0001F393 AI Vision Academy\n\n"
readme_content += "Don't forget to check out the **AI Vision Academy** to master Computer Vision.\n"
readme_content += "Join us here: [https://pysource.com/ai-vision-academy/](https://pysource.com/ai-vision-academy/)\n"

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme_content)

print("README.md created successfully.")
