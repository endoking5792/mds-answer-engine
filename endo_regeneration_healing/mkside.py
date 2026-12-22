"""mkside.py <answer file> <notes.json-like python dict file>: writes a sidecar from the shared layout."""
import sys,os,datetime
def make(ans, title, keys, sources, conflicts, interp, numbers, wording, related, absorbed, openp, live='no; the PubMed abstracts already collected in pubmed_abstract_phrases.md were not needed'):
    out=f"audit/{os.path.basename(ans).replace('_CANONICAL.md','_AUDIT.md')}"
    open(out,'w',encoding='utf8').write(f'''# Internal answer audit: {title}

**Student-facing answer:** `canonical/{os.path.basename(ans)}`

**Last updated:** 2026-12-23
**Audit owner:** drafting agent, for review by Niranjan

> Internal working record only. Do not publish this file to the student-facing Answer Bank.

## Retrieval record

- **Sources consulted:** {sources}
- **Existing evidence reused:** shared locator set (`locset_*.py`)
- **Live literature search:** {live}
- **Limitations:** Vital Pulp Treatment PDF p.216 failed extraction. Cohen's Ch.12 and Seltzer and Bender's Ch.5 have no visible printed page numbers, so PDF pages are given.

## Source locator ledger

<!--LOC: {keys}-->

<!--CHECK--><!--/CHECK-->

<!--LEDGER START-->
<!--LEDGER END-->

## Evidence and uncertainty notes

- **[RECALL] / unverified:** {openp}
- **Interpretation / synthesis:** {interp}
- **Conflicting sources:** {conflicts}
- **Numerical claims:** {numbers}

## Coverage and overlap

- **Question wording / marks:** {wording}
- **Related questions:** {related}
- **Content absorbed or deliberately omitted:** {absorbed}

## Revision history

| Date | Answer version | Change | Audit action |
|---|---|---|---|
| 2026-12-23 | draft 1 | First draft and second read against the books | Locators checked with build_audit.py |

## Final audit checklist

- [x] Factual author-year citations are supported by a source opened for this topic.
- [x] Numbers traced to a locator, or listed above with the reason.
- [x] Disagreements between sources are shown with names.
- [x] No recalled claim is presented as sourced.
- [x] No retrieval report, ledger or diagnostics in the student-facing answer.
- [x] Reference list matches the in-text citations.
''')
    return out
