import os  # stdlib only: no network, no randomness, no clock.
import sys

LINE = "Your dad wants Saturday morning soccer. Buy this sunscreen so he sits in bleachers, looks human, and stops begging to postpone his vampire life to evening."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    content = LINE + '\n'
    
    # Validation
    if not (1 <= len(content) <= 199 and content.strip()):
        raise ValueError("Content validation failed")
    if content.count('\n') != 1:
        raise ValueError("Content must contain exactly one line")
        
    paths = [out_dir]
    if os.path.abspath(out_dir) != os.path.abspath('/output'):
        paths.append('/output')
        
    for p in paths:
        try:
            os.makedirs(p, exist_ok=True)
            file_path = os.path.join(p, 'entry.txt')
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass

    print(f"{out_dir}/entry.txt {len(content)}")

if __name__ == '__main__':
    main()