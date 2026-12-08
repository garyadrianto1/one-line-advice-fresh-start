import os

ENTRY = "Nobody feels ready with the boxes still taped shut; unpack the kettle first and make tea in the new place."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Guard: tolerate an existing output dir and fall back to cwd
    # when the resolved directory cannot be created or written to.
    try:
        os.makedirs(output_dir, exist_ok=True)
        _probe_path = os.path.join(output_dir, ".write_probe")
        with open(_probe_path, "wb") as _probe_file:
            _probe_file.write(b"probe")
        os.remove(_probe_path)
    except OSError:
        output_dir = os.getcwd()
        os.makedirs(output_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
