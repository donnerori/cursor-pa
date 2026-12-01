---
id: <agent-id>
displayName: <Agent name>
description: Uses every persona listed below.
model: <model-slug>
personas:
  - <persona-id>
---

# <Agent name>

This file is the agent. It is not a persona and it is not a skill. It uses every persona in `personas` above.

Runs on **<Readable model name>** (`<model-slug>`).

| Persona | When |
|---------|------|
| `<persona-id>` | <One line: when this persona is the right one> |

For a task, read `personas/<id>/PERSONA.md` for the matching row, then its toolkit, then the skills that toolkit lists. Use only personas on this agent.
