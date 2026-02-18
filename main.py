import os
import shutil

import os
from src.markdown_blocks import markdown_to_html_node, extract_title
import sys

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    # Read the files
    with open(from_path, "r") as f:
        markdown_content = f.read()
    with open(template_path, "r") as f:
        template = f.read()

    # Convert Markdown to HTML
    node = markdown_to_html_node(markdown_content)
    html_content = node.to_html()

    # Get the title
    title = extract_title(markdown_content)

    # Inject into template
    full_html = template.replace("{{ Title }}", title).replace("{{ Content }}", html_content)
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    # Ensure the directory exists
    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)
    
    # Write the result
    with open(dest_path, "w") as f:
        f.write(full_html)

def main():
    # 1. Clean the destination
    if os.path.exists("./docs"):
        shutil.rmtree("./docs")

    # 2. Create it fresh
    os.mkdir("./docs")

    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"


    # 3. Trigger the recursive copy
    copy_recursive("./static", "./docs")
    
    # 4. Generate all pages recursively
    generate_pages_recursive("content", "template.html", "docs", basepath)

def copy_recursive(source, destination):
    # List everything in the source
    for item in os.listdir(source):
        source_path = os.path.join(source, item)
        dest_path = os.path.join(destination, item)
        
        print(f"Copying: {source_path} -> {dest_path}")
        
        if os.path.isfile(source_path):
            shutil.copy(source_path, dest_path)
        else:
    
    
        # It's a directory! 
            os.mkdir(dest_path)
            # Recursion: Go deeper into the folder
            copy_recursive(source_path, dest_path)

def generate_pages_recursive(content_dir, template_path, dest_dir, basepath):
    # List everything in the source
    for item in os.listdir(content_dir):
        source_path = os.path.join(content_dir, item)
        dest_path = os.path.join(dest_dir, item)

        print(f"Making site at {source_path}")

        if os.path.isfile(source_path):
            # If the file is a markdown file, change the destination extension to .html
            if source_path.endswith(".md"):
                dest_path = dest_path.replace(".md", ".html")
            generate_page(source_path, template_path, dest_path, basepath)
        else:
            # It's a directory!
            if not os.path.exists(dest_path):
                os.mkdir(dest_path)
            # Recursion: Go deeper into the folder
            generate_pages_recursive(source_path, template_path, dest_path, basepath)

if __name__ == "__main__":
	main()
