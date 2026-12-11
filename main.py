#!/usr/bin/env python3
"""Write the one-line recipe entry for make.fun."""

from pathlib import Path


RECIPE_PARTS = (
    "Pan-crisp 500g potato gnocchi in 75g salted butter, ",
    "fry 12 sage leaves in the foam until it smells like hazelnuts, ",
    "toss once: crackling, nutty, luxurious.",
)


def build_recipe() -> str:
    return "".join(RECIPE_PARTS)


def output_path() -> Path:
    grader_output = Path("/output/entry.txt")
    if grader_output.parent.is_dir():
        return grader_output
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 160
    assert recipe.strip() == recipe
    assert "\n" not in recipe and "\r" not in recipe

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    expected = recipe.encode("utf-8")
    destination.write_bytes(expected)

    written = destination.read_bytes()
    assert written == expected
    assert written.decode("utf-8") == recipe


if __name__ == "__main__":
    main()
