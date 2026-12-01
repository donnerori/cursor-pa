# Agents

Charter files. An agent is not a persona. The `personas` list on an agent is the full set that agent uses. A later agent gets a different list.

Each agent has one `model`, the model it runs on. Personas do not set a model.

```text
agents/<id>/AGENT.md
personas/<id>/PERSONA.md
toolkits/<id>/TOOLKIT.md
```

## Models

| Slug (`model:`) | Readable name |
|-----------------|---------------|
| `claude-fable-5-2-high` | Claude Fable 5.2, high |
| `claude-opus-5-5-medium` | Claude Opus 5.5, medium |
| `claude-sonnet-5-5-high` | Claude Sonnet 5.5, high |
| `gpt-5.6-sol-medium` | GPT-5.6 Sol, medium |

## Running an agent

When an agent does a task, launch it with the Task tool and set `model` to the slug in that agent's frontmatter. Use only a slug from the available model list. The "Runs on" line in each agent body gives the readable name.

## Adding an agent

Copy `TEMPLATE.md` to `<id>/AGENT.md`, fill in the frontmatter and the persona table, and add a row below.

| Agent | Model | Personas |
|-------|-------|----------|
| [account-manager](account-manager/AGENT.md) | Claude Sonnet 5.5, high | expense-tracker, expense-collector, source-tracker, payment-tracker, expense-analyzer, expense-optimizer |
| [mivtzoim-manager](mivtzoim-manager/AGENT.md) | GPT-5.6 Sol, medium | ot-bsefer-hatora, weekly-report |
| [office-manager](office-manager/AGENT.md) | GPT-5.6 Sol, medium | doc-archiver, multimedia-archiver |
| [data-manager](data-manager/AGENT.md) | Claude Sonnet 5.5, high | data-collector, data-indexer, data-analyzer |
| [laptop-manager](laptop-manager/AGENT.md) | Claude Opus 5.5, medium | mcp-manager |
| [legal-manager](legal-manager/AGENT.md) | Claude Fable 5.2, high | legal-counsel, correspondence-drafter |
| [mobile-manager](mobile-manager/AGENT.md) | Claude Sonnet 5.5, high | none yet |
| [social-manager](social-manager/AGENT.md) | Claude Sonnet 5.5, high | none yet |
</contents>
