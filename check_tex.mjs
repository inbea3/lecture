import fs from "node:fs";

const source = fs.readFileSync(new URL("./main.tex", import.meta.url), "utf8");
const withoutComments = source
  .split(/\r?\n/)
  .map((line) => line.replace(/(^|[^\\])%.*/, "$1"))
  .join("\n");

let depth = 0;
for (let i = 0; i < withoutComments.length; i += 1) {
  if (withoutComments[i] === "\\") {
    i += 1;
    continue;
  }
  if (withoutComments[i] === "{") depth += 1;
  if (withoutComments[i] === "}") depth -= 1;
  if (depth < 0) throw new Error(`Closing brace without opener at offset ${i}`);
}
if (depth !== 0) throw new Error(`Unbalanced braces: final depth ${depth}`);

const environmentPattern = /\\(begin|end)\{([^}]+)\}/g;
const stack = [];
for (const match of withoutComments.matchAll(environmentPattern)) {
  if (match[1] === "begin") {
    stack.push(match[2]);
  } else {
    const expected = stack.pop();
    if (expected !== match[2]) {
      throw new Error(`Environment mismatch: expected ${expected}, got ${match[2]}`);
    }
  }
}
if (stack.length) throw new Error(`Unclosed environments: ${stack.join(", ")}`);

const bibKeys = new Set([...source.matchAll(/\\bibitem\{([^}]+)\}/g)].map((m) => m[1]));
const citationKeys = new Set(
  [...source.matchAll(/\\cite\{([^}]+)\}/g)].flatMap((m) => m[1].split(",").map((x) => x.trim())),
);
for (const key of citationKeys) {
  if (!bibKeys.has(key)) throw new Error(`Undefined citation: ${key}`);
}

const labels = [...source.matchAll(/\\label\{([^}]+)\}/g)].map((m) => m[1]);
if (labels.length !== new Set(labels).size) throw new Error("Duplicate labels found");
const labelSet = new Set(labels);
for (const match of source.matchAll(/\\(?:ref|eqref)\{([^}]+)\}/g)) {
  if (!labelSet.has(match[1])) throw new Error(`Undefined reference: ${match[1]}`);
}

const chapters = [...source.matchAll(/\\chapter\{([^}]+)\}/g)].map((m) => m[1]);
if (chapters.length !== 6) throw new Error(`Expected 6 numbered chapters, found ${chapters.length}`);
if (!source.includes("\\end{document}")) throw new Error("Missing end of document");

console.log(JSON.stringify({
  status: "PASS",
  characters: source.length,
  lines: source.split(/\r?\n/).length,
  chapters,
  citations: [...citationKeys],
  bibliographyEntries: bibKeys.size,
  labels: labels.length,
}, null, 2));
