import os

def create_env_file(path):
    if not os.path.exists(path):
        print(f"Creating {path}...")
        with open(path, 'w') as f:
            pass  # Create empty file
    else:
        print(f"{path} already exists")

if __name__ == "__main__":
    create_env_file("backend/.env")
    create_env_file("ai_layer/.env") 
    create_env_file("web/.env")
    print("Environment files are ready!")