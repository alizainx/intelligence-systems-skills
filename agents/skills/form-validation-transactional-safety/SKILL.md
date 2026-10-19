---
name: form-validation-transactional-safety
id: ISS-127
token_budget: 800
chain_with: [deterministic-css-xpath-locators, spa-hydration-network-idle-sync, web-agent-token-budget-compression]
description: "Transactional web form automation, multi-step wizard state verification, file uploads, date-picker/combobox mastery, and pre-commit confirmation gates."
---
# `form-validation-transactional-safety` (ISS-127)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Transactional web form automation, multi-step wizard state verification, file uploads, date-picker/combobox mastery, and pre-commit confirmation gates.
- **Chain (`chain_with`)**: `deterministic-css-xpath-locators` (ISS-122) -> `spa-hydration-network-idle-sync` (ISS-123) -> `web-agent-token-budget-compression` (ISS-129) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Read-Back & Pre-Commit Confirmation Law: After populating any form field (`input`, `select`, `combobox`, `datepicker`), read back its live DOM value (`el.value` / `aria-checked` / selected chip text) to verify that React/Vue controlled state actually accepted the input, and STOP for explicit user confirmation before executing irreversible financial, booking, deletion, or submission actions.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Batch-fill independent text inputs on the same form step in a single atomic script action rather than spending one LLM reasoning turn per field (`5-10x` token and latency reduction).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. For custom React/ARIA comboboxes (`role='combobox'`) and datepickers, trigger proper input events (`focus -> fill/input -> wait for listbox options -> click matching option`) or set native value setters with `new Event('input', { bubbles: true })`.
2. Check inline validation errors (`[aria-invalid='true']`, `.error-message`, `[role='alert']`) immediately after blurring each required field before clicking `Next`/`Submit`.
3. Prevent double-submission on slow checkouts/forms by clicking the submit button at most once and monitoring the inflight `POST` request and disabled-button state.
4. Verify that all required information comes from user context or verified tool outputs — NEVER invent placeholder names, phone numbers, addresses, or payment details.
5. Capture the final confirmation number, receipt URL, or status banner verbatim upon completion.

## 5. Verification Gate
- `python3 -c 'import json; ...'`
