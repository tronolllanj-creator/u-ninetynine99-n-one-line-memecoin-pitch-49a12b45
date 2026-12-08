"""Entrypoint for the grader. Writes the required apology protocol line to entry.txt."""
# Entry validated: output is 1-160 chars, one line, deterministic.

os = __import__("os")
pathlib = __import__("pathlib")

LINE = "SORRY - The Apology Protocol: A deflationary asset whose entire roadmap is a single public confession of inadequacy written in Courier font."

def main() -> None:
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")
    if content.count("\n") != 1 or not content.endswith("\n"):
        raise ValueError("Must contain exactly one line")
        
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_dir = pathlib.Path(out_dir_env)
    out_dir.mkdir(parents=True, exist_ok=True)
    
    target_path = out_dir / "entry.txt"
    target_path.write_text(content, encoding="utf-8")
    
    print(target_path)
    print(len(content))
    
    # Best effort write to /output if different
    if out_dir.resolve() != pathlib.Path("/output").resolve():
        try:
            alt_dir = pathlib.Path("/output")
            alt_dir.mkdir(parents=True, exist_ok=True)
            (alt_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass

if __name__ == "__main__":
    main()
