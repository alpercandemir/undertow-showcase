import isNumber from "is-number";
export function volume(n: number) { return isNumber(n) && n >= 33 }
export function active(enabled: boolean) { return enabled === true }
