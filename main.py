"""Write the judged JavaScript JSON-cleanup program to /output/entry.txt."""

from pathlib import Path

JAVASCRIPT = """// Keep the first record per id, then sort by ascending numeric id.
// Every field of each surviving record is preserved unchanged.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  const records = input.trim() === "" ? [] : JSON.parse(input);
  const seen = new Set();
  const survivors = [];
  for (const record of records) {
    if (!seen.has(record.id)) {
      seen.add(record.id);
      survivors.push(record);
    }
  }
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(survivors));
});
"""

destination = Path("/output/entry.txt")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(JAVASCRIPT, encoding="utf-8")
