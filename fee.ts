import number from "is-number";
import { createRequire } from "node:module";
const required = createRequire(import.meta.url);
if (required("is-number/package.json").version !== "6.0.0") throw Error("wrong package");

export function fee(amount: number): number {
  console.log("APPLICATION_CANARY_17");
  return number(amount) && amount >= 100 ? 0 : 5;
}
