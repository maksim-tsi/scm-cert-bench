# TASK: Develop OpenRouter LLM Client with Reasoning Trace Support

**Status:** Completed (2026-03-21)

## 1. Objective
Implement a clean, officially supported LLM gateway integration using **OpenRouter** for DeepSeek-R1 reasoning, replacing the withdrawn AgentRouter effort. The client must return both the final answer and the reasoning trace (when available), with robust fallback extraction from `<think>...</think>` blocks.

## 2. Technical Specifications
* **Provider URL:** `https://openrouter.ai/api/v1` (OpenAI Chat Completions compatible).
* **Authentication:** Use `OPENROUTER_API_KEY` loaded from the repo `.env` file.
* **Target Model (fallback):** `deepseek/deepseek-r1` (override via `OPENROUTER_MODEL`).
* **Polite Headers (recommended by OpenRouter):**
  * `HTTP-Referer`: from `OPENROUTER_HTTP_REFERER` (fallback to repo URL)
  * `X-Title`: from `OPENROUTER_X_TITLE` (fallback `SCM-Cert-Bench`)
* **Reasoning Extraction:** Prefer native `reasoning_content` or `reasoning` fields; fallback to parsing `<think>...</think>` from `content`.
* **Temperature:** Do not force `temperature=0` by default; omit the parameter unless explicitly provided.

## 3. Action Plan

### Step 1: Restore Official SDK Dependency
* **File:** Update `requirements.txt`
* **Change:** Ensure `openai` is included (async `AsyncOpenAI` used for OpenRouter).

### Step 2: Implement the OpenRouter Client
* **File:** Create `generation/openrouter_client.py`
* **Implementation:** Use `AsyncOpenAI(base_url="https://openrouter.ai/api/v1", api_key=..., default_headers=...)`.
* **Method:** Implement `async def generate_with_reasoning(prompt: str, *, temperature: float | None = None, max_tokens: int | None = None) -> dict` returning:
  * `content`: final answer text
  * `reasoning`: reasoning trace text (may be empty depending on provider routing)

### Step 3: Cleanup AgentRouter Prototype Artifacts
* **Files:**
  * Delete `generation/agentrouter_client.py`
  * Remove/rename `scripts/test_agentrouter_client.py` (superseded)
  * Remove AgentRouter-specific env vars from `.env.example` (keep if still needed elsewhere; otherwise deprecate)

### Step 4: Implement Integration Test Script
* **File:** Create `scripts/test_openrouter_client.py`
* **Test Logic:**
  1. Load environment variables.
  2. Instantiate `OpenRouterClient`.
  3. Send: “If I have 3 apples and give away 1, but then buy a box containing twice what I have left, how many do I have? Think step-by-step.”
  4. **Assertion 1:** Successful API call (no exception).
  5. **Assertion 2:** `reasoning` is not empty (if OpenRouter/provider returns reasoning metadata or `<think>`).
  6. **Assertion 3:** `content` contains the correct final answer (`6`).
* **Output:** Print both `[REASONING TRACE]` and `[FINAL ANSWER]`.

---

## 4. Execution Steps & Progress Tracker
**@Assistant:** Update the checkboxes `[x]` below as you complete each step. Keep changes focused on OpenRouter.

- [x] **Step 1:** Add OpenRouter env vars to `.env.example` and verify `.env` config locally.
- [x] **Step 2:** Add `openai` dependency and install requirements.
- [x] **Step 3:** Implement `generation/openrouter_client.py`.
- [x] **Step 4:** Implement `scripts/test_openrouter_client.py`.
- [x] **Step 5:** Run the test script and paste console output below.

### Assistant Execution Log
*(Assistant: Paste the console output from your test run here)*

```text
Run: 2026-03-21 00:36:20 EET
Calling OpenRouter...
✓ API call succeeded

[REASONING TRACE]
Okay, let's go step-by-step.  

1. Start with 3 apples.  
2. Give away 1 apple:  
\( 3 - 1 = 2 \) apples left.  
3. Buy a box containing twice what I have left:  
Twice what's left is \( 2 \times 2 = 4 \) apples in the box.  
4. Add the box to what I currently have:  
\( 2 + 4 = 6 \) apples.  

So, in total, I now have **6 apples**.

[FINAL ANSWER]
After starting with 3 apples and giving away 1, you have 2 apples left. Buying a box containing twice that amount means adding 4 apples (since 2 × 2 = 4). Adding those to your remaining 2 gives you a total of 6 apples.

**Final answer: 6 apples**

✓ Success: reasoning captured and final answer validated.
```
