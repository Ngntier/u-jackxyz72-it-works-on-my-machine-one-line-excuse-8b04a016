import os

# One excuse, three confessions: timezone, env var, stale cache.
LINE = (
    "— my laptop had WIB time, a secret DEMO_MODE=1 and a cache from March; "
    "prod had none of them, so at 03:12 my boss watched it spin like a ceiling fan."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
