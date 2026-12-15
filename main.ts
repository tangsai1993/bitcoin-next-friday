// Bitcoin Next Friday entrypoint: emit the one-line call for the judge.
import { mkdirSync, writeFileSync } from "node:fs";

const line =
  "BTC closes Friday at $44,250: $463M of longs were just liquidated " +
  "and spot bids have not replaced them, so every bounce toward " +
  "$47,500 meets trapped sellers before it meets buyers.";

const out = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(out, { recursive: true });
writeFileSync(`${out}/entry.txt`, line + "\n");
writeFileSync(
  `${out}/dossier.json`,
  JSON.stringify({ title: "Bitcoin Next Friday", text: line }, null, 2),
);
console.log(`entry written: ${line}`);
