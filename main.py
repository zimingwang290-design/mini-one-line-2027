import os
import pathlib

def main():
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    
    text = "By 2027 my AI will do my job so well that my only remaining task is convincing it I was ever necessary."
    entry_file = out_path / 'entry.txt'
    chars_written = entry_file.write_text(text, encoding='utf-8')
    print(f"Wrote {chars_written} characters to {entry_file.name}")

if __name__ == '__main__':
    main()
