# PDF preview generation (include-review canvas)

Runtime artifacts only. Cache under `$MY_PA_HOME/invoices-output/_previews/`.  
**Never** commit PDF binaries or large base64 dumps into the plugin repo.

## Goal

First-page previews must be **readable** in the detail pane (amounts, Hebrew text, line items) — not tiny list thumbs.

## Current best practice (macOS)

As of the live canvas (`invoice-include-review.canvas.tsx`), prefer:

```bash
# Thumbnail PDF page 1 at high QL size
qlmanage -t -s 1600 -o "$PREVIEWS_RAW" "/path/to/invoice.pdf"

# Convert / resize to JPEG for embed
# Canonical: ~900px max edge, JPEG quality ~68
sips -s format jpeg -s formatOptions 68 -Z 900 "$RAW_PNG" --out "$JPG_OUT"
```

Then base64-encode into a data URL:

```text
data:image/jpeg;base64,<…>
```

Embed on each catalog row as `preview`. Do not leave low-res (~420px / q40 / `qlmanage -s 500`) thumbs if regenerating.

### Suggested cache layout

```
$MY_PA_HOME/invoices-output/_previews/
  jpg/     # durable JPEG cache keyed by period__folder__stem
  # optional temp dirs (hires/) — delete after embed
```

Stable cache key example: `{period}__{folder}__{pdf-stem}.jpg`

## Canvas display

- Detail pane: `width: 100%`, `height: auto`, `objectFit: contain`
- Scroll container `maxHeight` ~780px so Ori can pan the page
- Click preview → `dispatch({ type: "openFile", path: inv.relPath })`
- List column can stay compact; sharpness matters in the preview pane

## File size budget

Canonical live canvas (`invoice-include-review.canvas.tsx`): ~4.5MB with ~57 JPEG embeds is acceptable.  
If the IDE struggles:

1. Scope the catalog to one period first
2. Or lower JPEG quality slightly (keep ~900px edge; do not regress to ~420px)

## Concurrent edits

Another agent may be regenerating previews. Before rewriting the canvas:

1. Read the latest `invoice-include-review.canvas.tsx`
2. Prefer updating `INVOICES` embeds / img CSS over reverting UX (Include / Add-to-known / Apply)
3. Do not replace a just-upgraded hi-res embed set with older low-res cache
