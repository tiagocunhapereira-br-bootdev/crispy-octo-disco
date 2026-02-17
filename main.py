import os
import shutil

import os
from src.markdown_blocks import markdown_to_html_node, extract_title


def generate_page(from_path, template_path, dest_path):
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

    # Ensure the directory exists
    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)
    
    # Write the result
    with open(dest_path, "w") as f:
        f.write(full_html)

def main():
    # 1. Clean the destination
    if os.path.exists("./public"):
        shutil.rmtree("./public")
    
    # 2. Create it fresh
    os.mkdir("./public")
    
    # 3. Trigger the recursive copy
    copy_recursive("./static", "./public")
    generate_page("content/index.md", "template.html", "public/index.html")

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

if __name__ == "__main__":
	main()
