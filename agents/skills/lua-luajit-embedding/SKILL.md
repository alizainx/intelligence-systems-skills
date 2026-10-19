---
name: lua-luajit-embedding
id: ISS-026
token_budget: 800
chain_with: [c-systems-kernel, javascript-v8-eventloop, wasm-llvm-ir-lowering]
description: "Lua 5.4 / LuaJIT 2.1 NYI trace-compiler optimization, `local` register allocation, C API stack balance, and sandboxed environments."
---
# `lua-luajit-embedding` (ISS-026)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Lua 5.4 / LuaJIT 2.1 NYI trace-compiler optimization, `local` register allocation, C API stack balance, and sandboxed environments.
- **Chain (`chain_with`)**: `c-systems-kernel` (ISS-001) -> `javascript-v8-eventloop` (ISS-022) -> `wasm-llvm-ir-lowering` (ISS-050) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Ierusalimschy / Pall Trace-JIT Law: Declare all variables and cached stdlib functions `local` (`local sin = math.sin`), pre-size tables (`table.new(narr, nrec)`), and avoid `NYI` instructions inside LuaJIT hot loops.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Maintain strict 1-based contiguous array invariants (`#t` without `nil` holes) and verify C API stack balance (`lua_gettop(L)` unchanged on exit).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Sandbox untrusted Lua scripts by passing a restricted `env` table to `load(chunk, name, 't', safe_env)` (blocking bytecode `'b'`, `os`, `io`, `debug`, `package`).
2. Use `<close>` to-be-closed local variables (Lua 5.4 `local f <close> = io.open(...)`) for deterministic resource release.
3. Never concatenate strings in loops (`s = s .. chunk`); accumulate in a table and call `table.concat(buf)` (`O(N)`).
4. Guard Lua C API calls with `luaL_checktype`/`lua_pcall` so C host applications never longjmp across C++ RAII frames.
5. Bound instruction counts on untrusted scripts using `debug.sethook(co, quota_fn, '', max_insns)`.

## 5. Verification Gate
- `luac -p && luacheck --no-unused-args`
