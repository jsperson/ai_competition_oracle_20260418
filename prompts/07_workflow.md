# Prompt 07 — Workflow / Diagram Generation

**When:** After or parallel with slides/one-pager (minute 100-115)
**Time budget:** 10-15 minutes
**Input:** `research/synthesis.md` (Operational Workflow section)
**Output:** Mermaid diagram code → rendered PNG → inserted into `diagram_frame.pptx`

---

## Instructions

Generate a Mermaid diagram that visualizes the operational workflow described in the synthesis. The diagram must be:
- **Self-explanatory** — a judge should understand the process without narration
- **Complete** — show the full flow from trigger to resolution
- **Professional** — clean labels, logical flow direction, not too dense

### Diagram Type Selection

Choose the Mermaid diagram type that best fits the challenge:

| Scenario | Mermaid Type | Example |
|---|---|---|
| Process / workflow with steps | `graph TD` or `graph LR` | Order fulfillment, customer journey |
| Escalation / decision tree | `graph TD` with decision nodes `{}` | Incident response, support routing |
| Timeline / phases | `gantt` | Implementation roadmap |
| System architecture | `graph LR` with subgraphs | Platform architecture |
| User journey | `journey` | Customer experience mapping |
| Organizational | `graph TD` | Team structure, reporting lines |

### Standard Workflow Shape (Incident Response / Escalation)

If the challenge asks for an operational workflow with escalation paths, use this proven shape:

```mermaid
graph TD
    A[Trigger Event] --> B[Triage & Classification]
    B --> C{Severity?}
    C -->|P1 - Critical| D[L3: Senior Escalation]
    C -->|P2 - High| E[L2: Specialist Response]
    C -->|P3 - Medium| F[L1: Standard Handling]
    C -->|P4 - Low| G[Self-Service / Auto-Resolve]
    D --> H[Executive Communication]
    E --> I[Team Communication]
    D --> J[Containment & Resolution]
    E --> J
    F --> J
    J --> K[Verification & Monitoring]
    K --> L[Postmortem / Retrospective]
    L --> M[Process Improvement]
    M -.-> A
```

Adapt the labels to match the specific challenge domain. The shape stays the same — only the nouns change.

### Rendering Pipeline

1. **Generate Mermaid code** and save to `research/workflow.mmd`
2. **Render to PNG:**
   ```bash
   npx -p @mermaid-js/mermaid-cli mmdc -i research/workflow.mmd -o out/workflow.png -t neutral -w 2000
   ```
3. **Insert into diagram frame** (manually or via script):
   - Open `templates/diagram_frame.pptx`
   - Replace the placeholder with the rendered PNG
   - Save to `out/diagram.pptx`

### Fallback: mermaid.ink (if npx fails)

URL-encode the Mermaid code and fetch from the web API:
```bash
# Base64 encode the mermaid code
cat research/workflow.mmd | base64 | tr -d '\n' > /tmp/mmd_b64.txt
# Fetch the rendered image
curl -o out/workflow.png "https://mermaid.ink/img/$(cat /tmp/mmd_b64.txt)"
```

### Diagram Quality Rules

1. **Max 15 nodes.** More than that and it becomes unreadable at presentation size.
2. **Decision nodes use `{}`** — diamonds are the universal "decision" shape.
3. **Consistent naming.** All caps for categories ("L1", "P1"), title case for actions ("Triage & Classification").
4. **Left-to-right for processes, top-down for hierarchies.** Match the natural reading direction.
5. **Dotted lines for feedback loops** (`-.->` in Mermaid).
6. **Color nodes by type** if the diagram supports it (use theme colors after swap).
7. **Label every edge** on decision nodes — the judge shouldn't have to guess what "yes" and "no" mean.

### Alternative Diagrams

If the challenge doesn't ask for a workflow specifically, you might need:

**Architecture Diagram:**
```mermaid
graph LR
    subgraph Frontend
        A[Web App] --> B[Mobile App]
    end
    subgraph Backend
        C[API Gateway] --> D[Service Layer]
        D --> E[Database]
    end
    A --> C
    B --> C
```

**Market Map:**
```mermaid
quadrantChart
    title Market Position
    x-axis Low Feature Set --> High Feature Set
    y-axis Low Price --> High Price
    quadrant-1 Enterprise Leaders
    quadrant-2 Premium Niche
    quadrant-3 Budget Options
    quadrant-4 Our Sweet Spot
    Competitor A: [0.7, 0.8]
    Competitor B: [0.5, 0.5]
    Us: [0.6, 0.3]
```

### Output
Save Mermaid code to `research/workflow.mmd`, render to `out/workflow.png`, confirm image dimensions and readability.
