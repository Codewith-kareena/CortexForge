import os
import zipfile

def create_zip(source_dir, output_filename):
    # Directories and files to exclude
    excludes = {
        'node_modules', '.next', 'venv', '.venv', '__pycache__', 
        '.git', '.pytest_cache', 'alembic', '.vscode', 'cortexforge.db'
    }
    
    with zipfile.ZipFile(output_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            # Modify dirs in-place to skip excluded directories
            dirs[:] = [d for d in dirs if d not in excludes]
            
            for file in files:
                # Skip excluded files or the zip file itself
                if file in excludes or file == os.path.basename(output_filename) or file.endswith('.pyc'):
                    continue
                
                file_path = os.path.join(root, file)
                # Calculate the path relative to the source directory
                arcname = os.path.relpath(file_path, source_dir)
                zipf.write(file_path, arcname)

if __name__ == '__main__':
    source_directory = '.'
    output_zip = 'CortexForge_v1.0.0.zip'
    create_zip(source_directory, output_zip)
    print(f"Project successfully exported to {output_zip}")
