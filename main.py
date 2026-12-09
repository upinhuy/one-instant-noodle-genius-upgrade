# SPDX-License-Identifier: MIT
"""Write the one-sentence instant-noodle upgrade to /output/entry.txt."""

ENTRY = (
    "Stir in one spoonful of sizzling chili crisp—ruby oil, crunchy "
    "garlic, smoky heat—so every slippery strand slurps like a "
    "chef-made bowl of fire and silk."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert "\n" not in ENTRY
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
