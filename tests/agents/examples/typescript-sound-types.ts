// Branded ids: type-only distinction, erased at runtime (node strips the annotations).
type UserId = number & { readonly __brand: "UserId" };
const userId = (n: number): UserId => { if (!Number.isInteger(n) || n < 0) throw new RangeError("bad id"); return n as UserId; };
const xs: number[] = [1, 2, 3];
const at = (i: number): number | undefined => xs[i];     // noUncheckedIndexedAccess discipline
if (at(5) !== undefined) throw new Error("oob returned a value");
let threw = false;
try { userId(-1); } catch { threw = true; }
if (!threw || userId(7) !== 7) throw new Error("brand constructor");
console.log("OK");
