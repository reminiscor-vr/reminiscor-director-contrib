# llm-text

Text written by another model, not by Claude: Grok, DeepSeek, Kimi, Qwen, GLM, Mistral, Meta Muse, Gemini, GPT or Claude itself, through ComfyUI's OpenRouter partner node. It is a `text` generation (`guide workflows`, § A text answer): priced, shown on a Run card and counted in the project's spend like any paid run, with the creator's Comfy account. Nothing to install; the plugin has no program, only the workflow.

On the Canvas it is three cards in a line: the **request** (a Prompt you write), the run, and the **answer** (another Prompt, the model's text). The request stays, so the creator sees what the model was asked and can ask again.

## When to use it

The creator names a model or OpenRouter for a piece of text: "write the next episode with Grok", "ask DeepSeek for five loglines", "let Kimi draft chapter 3", "show me how GPT would write this scene", "compare Grok and DeepSeek on this".

Not for:

- **Text nobody asked another model for.** Claude writes the Story, scripts, prompts and prose itself, with the story skills; this costs money and the creator's yes each time. Never reach for it on your own.
- **Facts or the web.** No model here searches; the Perplexity Sonar models are left out.
- **Pictures, video, sound.** Those are other kinds.

## How

1. **Once per project**, put the workflow in:

   ```bash
   reminiscor-director plugin workflow llm-text openrouter --project <p>
   ```

   It becomes the project workflow `llm-text-openrouter`. Its first run is marked `new_workflow`: say **NEW WORKFLOW** on that item of the Run card.

2. **Write the request as its own Prompt.** The model sees this text and the system prompt, nothing else: no Story, no script, no earlier episodes. So the request carries everything it needs, read fresh from the project (`story show`, `script show --episode N`, `episode show`, whatever the step's own skill reads): what to write and for which Episode, the characters with their voices, what happened before and where it must end (the Episode's `handoff` and `viewer`), the format (scenes with action and lines, prose, a list), the language, the length. Give facts, not your own draft: the creator asked for the other model's writing.

   ```bash
   reminiscor-director project prompt new <p> --name ep05_request --text @<work>/ep05_request.md --card "for x-ai/grok-4.5: Episode 5's script"
   ```

   Name it after what it asks for, `_request` at the end. Asking again with changes is `project prompt edit`, its next version.

   Then tint it grey, right after it is made, so a request to a model reads apart from the prompts that make pictures and video:

   ```bash
   reminiscor-director project canvas set <p> --layout '{"tints": {"asset:ep05_request": "#e8eaed"}}'
   ```

   Every `_request` card gets this grey and nothing else does; the answer keeps the Prompt's own colour. The tint is layout only, and the creator may change it (C on the Canvas): don't put it back.

3. **Price it, show the Run card, generate**, as any paid run:

   ```json
   {"kind": "text", "workflow": "llm-text-openrouter", "prompt": "prompt:ep05_request", "asset": "ep05_grok",
    "settings": {"gen_model": "x-ai/grok-4.5"}}
   ```

   `asset` names the answer's Prompt: after the episode or piece and the model (`ep05_grok`, `loglines_deepseek`). The same name again is its next version. The node bills per thousand tokens, in and out, which `price` can't count yet: it gives the item as price unknown (`+ 1 unknown`). On the Run card put the model and that it is billed by tokens, cents for a short piece, more with `high` reasoning; it still needs the creator's yes.

4. **Read the answer** with `project prompt show <p> ep05_grok` and show it to the creator. It is a draft, not yet part of the Story.

5. **Land it only on the creator's word**, where the skill that owns that step lands its result, with that skill's checks: an episode's script through `episode-scripts`, a chapter through `prose-telling`, loglines or ideas through `greenlight`. Say what it contradicts in the Story before it lands, as for any text. Keep the model's words; fix only what breaks the Story, and say what you changed. The answer's Prompt stays on the Canvas as the record of what the model wrote.

## Settings (spec `settings`)

- `gen_model`: the model; default `x-ai/grok-4.5`. Names as the creator says them: Grok `x-ai/grok-4.5` (`grok-4.20`, `grok-4.3` cheaper), DeepSeek `deepseek/deepseek-v4-pro` (`v4-flash`, `v3.2` cheaper), Kimi `moonshotai/kimi-k3`, Qwen `qwen/qwen3.6-plus`, GLM `z-ai/glm-5`, Mistral `mistralai/mistral-medium-3-5`, Muse `meta/muse-wonder`, Gemini `google/gemini-3.5-flash`, GPT `openai/gpt-5.6-sol`, Claude `anthropic/claude-opus-5`. `price` lists every choice. When the creator names only the maker, take the first of its list here and say which.
- `gen_model_reasoning_effort`: `off` (default), `low`, `medium`, `high`. Thinking costs output tokens; raise it only when the creator asks, or for planning (an arc, a season) rather than writing.
- `gen_system_prompt`: by default, answer with the text asked for only, no preface or notes, in the request's language. Change it only to give the model a role the creator wants ("you are a writer of Korean short dramas").
- `gen_seed`: 0 (default) sends none; most models take it as a hint only.

## Pitfalls

- An empty or short answer, or one that talks about the task instead of doing it, is still paid: show it, and offer to ask again with a clearer request rather than running it again unchanged.
- Long requests cost input tokens on every run. Put in what the piece needs, not the whole Story.
- Two models on one request: two specs with the same `prompt` and different `asset` and `gen_model`, on one Run card.
