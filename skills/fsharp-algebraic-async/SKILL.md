---
name: fsharp-algebraic-async
id: ISS-033
token_budget: 700
chain_with: [csharp-dotnet-simd, ocaml-modules-effects, haskell-ghc-laziness-types]
description: "F# 8 algebraic domain modeling (Discriminated Unions, Units of Measure), `Async`/`Task` computation expressions, and `[<Struct>]` records."
---
# `fsharp-algebraic-async` (ISS-033)

## 1. First-Principles Invariant
- Syme Algebraic-Domain & Units-of-Measure Law: Attach compile-time SI units (`[<Measure>] type m; [<Measure>] type s; float<m/s>`) to physical quantities so dimensional mismatches fail to typecheck.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Model workflows as pure pipelines (`input |> validate |> bind compute |> map format`) over Discriminated Unions (`Result<'T, DomainError>`) with `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Enable warning `FS0025` (incomplete pattern matches) as an error so every union case is handled exhaustively.
2. Mark high-frequency small unions and tuples `[<Struct>]` to eliminate heap boxing on the .NET CLR.
3. Use `use file = ...` (or `use!`) inside computation expressions for deterministic `IDisposable` cleanup.
4. Ensure recursive functions in tail position are verified with `[<TailCall>]` (F# 8+).
5. Forbid `Unchecked.defaultof<_>` and mutable state outside encapsulated local algorithms.

## 4. Verification Gate
- `dotnet build -warnaserror && dotnet test`
