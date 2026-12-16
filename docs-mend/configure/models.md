# Models and keys

Juci reaches models through [LiteLLM](https://docs.litellm.ai/docs/providers), so most providers work. Model
names carry the provider: `anthropic/claude-haiku-4-5-20251001`, `openai/gpt-5.4`, `gemini/<model>`.

## Choosing a model

| How | Lasts |
|---|---|
| `/model <name>` at the opening prompt | saved as the default |
| `mend -m <name>` | this run |
| `MSWEA_MODEL_NAME` in `~/.config/mend/.env` | the default |

## Keys

Type `/key` at the opening prompt. Juci asks for the variable matching the current model's provider, hides what
you type, strips spaces and line breaks picked up when copying, saves it in `~/.config/mend/.env` and tests it
with a one-token request:

| You see | Meaning |
|---|---|
| `Saved. … accepts this key ✓` | ready |
| `Saved, but … rejected this key` | wrong key: run `/key` again |
| `Saved. Could not test it: …` | not about the key: model name, quota or network |

Keys typed at `/key` are not added to the input history.

## Cost

The step line shows the cost so far; `/cost` adds the context size. A run stops at **$3** by default
(*This crack runs deep*). Change it with `mend -l 5`, or `mend -l 0` for no limit. There is no step limit.

Prices come from LiteLLM's price list. For a model it does not know, set
`-c model.cost_tracking=ignore_errors`.
