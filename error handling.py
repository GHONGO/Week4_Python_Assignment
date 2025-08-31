def file_processing():
    while True:
        try:
            input_filename = input("Enter filename to read (or 'quit'): ").strip()
            
            if input_filename.lower() == 'quit':
                break
            
            if not input_filename:
                continue
            
            content = read_file(input_filename)
            modified_content = process_content(content)
            output_filename = create_output_filename(input_filename)
            write_file(output_filename, modified_content)
            
            print(f"Success! Output: {output_filename}")
            
        except FileNotFoundError:
            print(f"Error: File '{input_filename}' not found.")
        except PermissionError:
            print(f"Error: Permission denied for '{input_filename}'.")
        except IOError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

def read_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except UnicodeDecodeError:
        with open(filename, 'r', encoding='latin-1') as file:
            return file.read()

def process_content(content):
    if not content:
        return content
    
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
        cleaned_line = line.strip()
        if cleaned_line:
            modified_line = f"{i:3d}. {cleaned_line.upper()}"
            modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def create_output_filename(input_filename):
    from datetime import datetime
    import os
    
    base, ext = os.path.splitext(input_filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{base}_modified_{timestamp}{ext}"

def write_file(filename, content):
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(content)

if __name__ == "__main__":
    file_processing()
