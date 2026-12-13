import os

# One line of restraint: the config is mostly damage control.
EXCUSE = (
    "Hello World was line 1; the other 399 negotiate with my defaults "
    "so it won't also deploy itself, invoice the client, and email legal."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
