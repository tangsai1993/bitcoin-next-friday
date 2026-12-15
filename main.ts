// Bitcoin Next Friday, minimal retry draft (prepared 2026-12-15, not submitted).
// One job only: write the one-line call to the output directory and print it.
// No game dossier, no screenshots, no child processes, no reads from the repo.
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const CALL =
  "BTC closes Friday at $44,250: $463M of longs were just liquidated " +
  "and spot bids have not replaced them, so every bounce toward " +
  "$47,500 meets trapped sellers before it meets buyers.";

const out = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(out, { recursive: true });
writeFileSync(join(out, "entry.txt"), CALL + "\n", "utf8");
console.log(CALL);
