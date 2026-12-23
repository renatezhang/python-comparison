// Highlights code lines marked with "# [by hand]" (yellow), "# [built in]" (green) or "# [example]" (blue) on every page.
// Listed under "plugins" in myst.yml; the colours are in site/style.css.
// The live code boxes use the first part of this file too (see live_code.py).

const EXAMPLE = "# [example]";

/** Numbers of the lines to highlight, counted from 1.
 *  - Marker at the end of a line: this line.
 *  - Marker in a comment of its own: the comment and the code below it, up to the next empty line;
 *    if this code starts with a block (for, if, with ...), only this block.
 *  - "# [example]": everything from the marker to the end of the code.
 */
export function markedLines(code, marker) {
  const lines = code.split("\n");
  const indent = line => line.length - line.trimStart().length;
  const found = new Set();
  if (marker === EXAMPLE) {
    const start = lines.findIndex(line => line.includes(marker));
    return start < 0 ? [] : lines.map((_, i) => i + 1).slice(start);
  }
  lines.forEach((line, i) => {
    if (!line.includes(marker)) return;
    found.add(i + 1);
    if (!line.trimStart().startsWith("#")) return;
    let next = i + 1;
    while (next < lines.length && lines[next].trimStart().startsWith("#")) found.add(++next);
    if (next >= lines.length || !lines[next].trim()) return;
    const block = /^\s*(for|if|with|while|def|class|try)\b/.test(lines[next]);
    const depth = indent(lines[next]);
    for (let k = next; k < lines.length && lines[k].trim(); k++) {
      if (block && k > next && indent(lines[k]) <= depth) break;
      found.add(k + 1);
    }
  });
  return [...found].sort((a, b) => a - b);
}

// --- Jupyter Book plugin ---
const BY_HAND = "# [by hand]", BUILT_IN = "# [built in]";

function visit(node) {
  if (node.type === "code" && node.value && (node.lang ?? "python").includes("python")) {
    const byHand = markedLines(node.value, BY_HAND), builtIn = markedLines(node.value, BUILT_IN);
    const example = markedLines(node.value, EXAMPLE);
    if (byHand.length || builtIn.length || example.length) {
      node.emphasizeLines = [...byHand, ...builtIn, ...example];
      node.showLineNumbers = true; // the theme highlights lines only then; style.css hides the numbers
      // The theme knows only one kind of highlighting, so the green lines are named in the class;
      // examples have a cell of their own, in which all highlighted lines are blue
      node.class = [node.class, example.length && "example-code", ...builtIn.map(n => `built-in-${n}`)].filter(Boolean).join(" ");
    }
  }
  // An explanation that starts with a marker gets the same colour as the code
  const first = node.children?.[0];
  if (node.type === "paragraph" && first?.type === "inlineCode") {
    const name = { [BY_HAND]: "marker-by-hand", [BUILT_IN]: "marker-built-in", [EXAMPLE]: "marker-example" }[first.value];
    if (name) node.children = [{ type: "span", class: name, children: node.children }];
  }
  (node.children ?? []).forEach(visit);
}

export default {
  name: "Code markers",
  transforms: [{
    name: "code-markers",
    doc: "Highlights code lines marked with # [by hand], # [built in] or # [example].",
    stage: "document",
    plugin: () => tree => visit(tree),
  }],
};
