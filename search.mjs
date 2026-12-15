export function query(options) {
  console.log("S18_PRIVATE_MARKER");
  if (options === undefined) return "default";
  return options.q ?? "default";
}
