import os

def print_dir_tree(root_dir, prefix=""):
    for item in sorted(os.listdir(root_dir)):
        path = os.path.join(root_dir, item)
        if os.path.isdir(path):
            print(f"{prefix}📁 {item}/")
            print_dir_tree(path, prefix + "    ")
        else:
            print(f"{prefix}📄 {item}")

# Replace this with your algo project path
project_path = os.getcwd()  # or specify the path directly
print_dir_tree(project_path)