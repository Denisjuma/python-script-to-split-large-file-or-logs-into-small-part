import sys

def split_file(filename, lines_per_file=5000):
    with open(filename, 'r', encoding='utf-8') as f:
        i = 0
        out = []
        for line in f:
            out.append(line)
            if len(out) >= lines_per_file:
                with open(f"log_part_{i}.txt", 'w', encoding='utf-8') as out_file:
                    out_file.writelines(out)
                i += 1
                out = []
        if out:
            with open(f"log_part_{i}.txt", 'w', encoding='utf-8') as out_file:
                out_file.writelines(out)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python split_file.py your_log.txt")
    else:
        split_file(sys.argv[1], 5000)
