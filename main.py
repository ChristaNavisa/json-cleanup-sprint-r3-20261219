import os

ENTRY = """// Keep the first whole record for each id, then order ids numerically.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();

for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare directly: subtraction can round at large safe-integer ids.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    """Write the entry program text to the harness output file."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(ENTRY)


if __name__ == "__main__":
    main()
