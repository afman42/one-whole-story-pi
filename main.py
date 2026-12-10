import os


ENTRY_TEXT = "Every winter, June knitted a red scarf for the son who never came home from the war; the winter she died, the village wrapped its memorial in forty scarves, and the newest still smelled of her hands."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 240
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output:
        output.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
