// Entrypoint shim: run the Python entry writer in main.py.
import { execFileSync } from "node:child_process";
execFileSync("python3", ["main.py"], { stdio: "inherit" });
