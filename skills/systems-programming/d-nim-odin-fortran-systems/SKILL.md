---
name: d-nim-odin-fortran-systems
description: Engineer and verify systems and numerical software in D, Nim, Odin, and Modern Fortran (2008/2018), enforcing D @safe/@nogc attributes, Nim ORC deterministic destructors, Odin explicit context allocators, and Fortran column-major unit-stride loops with explicit intent(in/out).
allowed-tools: execute_bash view_file write_to_file
---

# D, Nim, Odin & Modern Fortran Systems Engineering

Engineer and verify systems and numerical software in D, Nim, Odin, and Modern Fortran (2008/2018), enforcing D @safe/@nogc attributes, Nim ORC deterministic destructors, Odin explicit context allocators, and Fortran column-major unit-stride loops with explicit intent(in/out).

## A. Identity

- **Skill Name**: `d-nim-odin-fortran-systems`
- **Domain**: `systems-programming`
- **Specialization**: D (@safe/@nogc), Nim (ORC), Odin (Context Allocators) & Fortran 2018 Column-Major Arrays
- **Version**: `1.0.0`
- **Purpose**: Enforce production-grade language semantics, type soundness, memory/resource safety, ABI interoperability, and automated verification.
- **Supported Tasks**: Architecture design, implementation, memory/concurrency auditing, build/toolchain integration, debugging, and verification.
- **Required Knowledge**: Fortran 2018 ISO/IEC 1539-1:2018, D Language Spec, Nim ORC Manual, Odin Spec
- **Dependencies**: Host compilers/interpreters (`gcc`, `g++`, `as`, `ld`, `python3`, `node`, `bash`, `perl`, `sqlite3`) and target CI toolchains.
- **Compatibility Requirements**: Model-agnostic Markdown + progressive disclosure.

## B. Activation Criteria

### When to Use

- Activate when writing, refactoring, debugging, optimizing, or auditing code in `D (@safe/@nogc), Nim (ORC), Odin (Context Allocators) & Fortran 2018 Column-Major Arrays`.
- Activate when verifying memory safety, concurrency invariants, build reproducibility, or FFI/ABI boundaries.

### Technical Triggers

- D (`.d`, `@safe`, `@nogc`), Nim (`.nim`, `--mm:orc`), Odin (`.odin`, `context.allocator`), Fortran (`.f90`, `implicit none`, `intent`).

### Prerequisites

- Target OS, CPU architecture (`x86_64`, `AArch64`, `RISC-V`, `wasm32`), and runtime mode (hosted vs. freestanding).

### When NOT to Use

- Do not conflate full programming languages with hardware description languages (HDLs), query languages, or compiler IRs; route each to its exact specialization.

## C. Problem Understanding

Execute this 8-step intake protocol before generating code:

1. **Identify the Engineering Problem**: Define the exact functional, latency, and resource requirements.
2. **Extract Explicit Requirements**: Record language version, API signatures, and error-handling contracts.
3. **Identify Hidden Technical Constraints**: Surface integer overflow, aliasing, lifetime/GC pressure, nullability, and concurrency hazards.
4. **Determine Environmental Limitations**: Probe whether the native compiler/runtime is installed in the sandbox or requires target-toolchain verification.
5. **Identify Applicable Standards**: Enforce Fortran 2018 ISO/IEC 1539-1:2018, D Language Spec, Nim ORC Manual, Odin Spec.
6. **Separate Known Facts from Assumptions**: Partition verified target platform facts from disclosed assumptions.
7. **Identify Missing Critical Information**: Apply safe, deterministic defaults when non-blocking.
8. **Establish Measurable Acceptance Criteria**: Zero compiler/linter warnings, zero sanitizer/memory traps, and 100% pass across nominal, boundary, and adversarial tests.

## D. Technical Reasoning Protocol

Follow `UNDERSTAND -> PLAN -> IMPLEMENT -> COMPILE -> TEST -> VERIFY -> REVIEW` across the 12 mandatory language dimensions:

1. **Syntax & Semantics**: In Fortran, always write `implicit none`, declare `intent(in/out/inout)`, and nest loops outer-`j` / inner-`i` for unit-stride column-major access; in D use `@safe pure nothrow @nogc`; in Odin scrub `context.temp_allocator` per frame.
2. **Type System**: Enforce strict static typing, exhaustive pattern/union matching, or runtime schema guards.
3. **Memory & Resource Management**: Guarantee deterministic cleanup (RAII, `defer`/`errdefer`, ownership borrow checking, or context managers).
4. **Standard Library Discipline**: Prefer bounds-checked, allocation-explicit standard containers.
5. **Build & Package Management**: Lock dependency hashes and enforce reproducible compiler flags.
6. **Compiler / Interpreter Invocation**: Enable maximum warning and static-analysis gates (`-Wall -Wextra -Werror -Wpedantic -fanalyzer`).
7. **Debugging**: Preserve frame pointers (`-fno-omit-frame-pointer`) and symbol tables (`-g`) for deterministic stack traces.
8. **Testing**: Exercise positive, zero/empty boundary, overflow, and malformed input paths.
9. **Performance Optimization**: Optimize data layout (contiguous arrays/slices) and algorithmic complexity before micro-tuning.
10. **Security Hardening**: Prevent buffer overflows, injection (SQL/shell), and timing side-channels.
11. **Interoperability (FFI / ABI)**: Enforce C ABI layout (`#[repr(C)]` / `extern "C"`), alignment, and panic/exception containment across FFI boundaries.
12. **Production Engineering Practices**: Document operational invariants, complexity bounds, and verification status (`VERIFIED` vs. `PARTIALLY VERIFIED`).

## E. Verification Protocol

### Verification Methods and Test Requirements

Build and run the nominal, boundary, and negative cases with the target toolchain listed under Dependencies (strict warnings, sanitizers/analyzers where available), and record the exact toolchain status.

### Failure Conditions, Boundary Cases, and Tolerances

- **Failure Conditions**: Any compiler error, warning under `-Werror`, sanitizer fault, memory leak, or failed unit assertion.
- **Boundary Cases**: Empty/zero-size inputs, maximum type limits (`SIZE_MAX`, `INT64_MAX`, `NaN`), and resource exhaustion.
- **Numerical & Semantic Tolerances**: Exact integer/state equivalence (`0` tolerance) and IEEE 754 relative bounds where applicable.
- **Safety and Performance Criteria**: Deterministic time and space complexity.
- **Reproducibility Requirements**: Log exact tool versions and distinguish native host execution from target-toolchain CI checks in `validation.md`.

## Multi-Stage Quality Assurance Workflow

1. **Stage 1 (Requirement Verification)**: Confirm language version, ABI, and API contracts.
2. **Stage 2 (Technical Verification)**: Audit type soundness, memory lifetimes, and concurrency ordering.
3. **Stage 3 (Implementation Verification)**: Compile/execute nominal tests.
4. **Stage 4 (Edge-Case Verification)**: Stress-test boundary, overflow, and malformed inputs.
5. **Stage 5 (Independent Review)**: Run orthogonal static analysis (`-fanalyzer` / AST audit) or sanitizer checks (`ASan`/`UBSan`).
6. **Stage 6 (Final Validation)**: Classify as `VERIFIED` (when native compiler/runtime executed) or `PARTIALLY VERIFIED` (when target compiler is absent in VM and verified via AST/behavioral model).

## Gotchas and Error Detection

Report all language defects using the 6-field schema (Description, Severity, Root Cause, Potential Consequences, Proposed Correction, Verification Procedure):

- **Silent Integer Overflow & Truncation**: Always guard size multiplications (`count > SIZE_MAX / sizeof(T)`) and narrowing casts.
- **Unchecked FFI Boundary Unwinding**: Never allow exceptions or panics to unwind across an `extern "C"` ABI boundary.
