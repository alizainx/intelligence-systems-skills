---
name: powershell-strict-pipeline
id: ISS-029
token_budget: 700
chain_with: [bash-posix-hardened, csharp-dotnet-simd, oauth2-mtls-zero-trust-auth]
description: "PowerShell 7+ (`Set-StrictMode -Version Latest`), strongly typed CmdletBinding pipelines, `$ErrorActionPreference = 'Stop'`, and JEA security."
---
# `powershell-strict-pipeline` (ISS-029)

## 1. First-Principles Invariant
- Snover Object-Pipeline Law: Emit structured `[PSCustomObject]` records to the pipeline rather than parsing formatted text, and enforce `Set-StrictMode -Version Latest` + `$ErrorActionPreference = 'Stop'`.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Write advanced functions with `[CmdletBinding(SupportsShouldProcess)]` and `[Parameter(Mandatory, ValueFromPipeline)]` with `[ValidateNotNullOrEmpty()]` attributes.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Ban `Invoke-Expression` (`iex`) and plaintext passwords; use `[PSCredential]` and `SecureString` (`ConvertFrom-SecureString`).
2. Filter at the source provider (`Get-ChildItem -Filter *.log`) before pipeline `Where-Object` stages.
3. Check `$LASTEXITCODE -ne 0` after every native executable invocation.
4. Dispose `.NET` `IDisposable` objects inside `try { ... } finally { $stream.Dispose() }`.
5. Sign production scripts (`Set-AuthenticodeSignature`) and audit with `Invoke-ScriptAnalyzer -EnableExit`.

## 4. Verification Gate
- `pwsh -NoProfile -Command "Invoke-ScriptAnalyzer -Path . -Severity Warning,Error -EnableExit"`
