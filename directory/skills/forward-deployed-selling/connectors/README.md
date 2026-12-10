# Connectors

How the `account-context` agent fills the Deal Record and Context Stack from the seller's own systems. Each file maps one source's objects and fields to FDS record fields. The agent reads the mapping for every connector present in the session, pulls only the listed fields, and labels each row `KNOWN [connector:object:id]`.

| Source | File | Fills |
| --- | --- | --- |
| Salesforce | `salesforce.md` | Deal Record (all fields), Context Stack · interaction, stakeholder |
| HubSpot | `hubspot.md` | Deal Record (all fields), Context Stack · interaction, stakeholder |
| Gmail / Outlook | `mail.md` | Context Stack · interaction, engagement_context on the Stakeholder Profile |
| Google / Outlook Calendar | `calendar.md` | Context Stack · interaction (meetings), timing |
| Google Drive / SharePoint | `files.md` | Business Record · proof, Context Stack · company (prior decks, notes) |
| PitchBook (optional, paid) | `pitchbook.md` | Context Stack · company (financial signals), account_type, timing |
| Crunchbase (optional, paid) | `crunchbase.md` | Context Stack · company (financial signals), account_type, timing |
| Any other CRM, knowledge base, warehouse, recorder or MCP server | `generic.md` | Discovered once by field meaning, mapping saved to project memory, corrected by the seller |

A source with no named map is handled by `generic.md`: the agent classifies it, probes one record, maps fields by meaning to the fixed FDS schema, and saves the map. No connector present → the agent says so, and the fields stay `unknown`. The agent never substitutes web data for an Interaction-layer field; prior contact is private data and comes only from these sources or the seller.

## Adding a source

Copy `salesforce.md`, keep the three sections (Objects, Field map, Query rules), and name the MCP tool calls the agent should make. The mapping is prose a model reads, not code; keep it under 80 lines.

## Privacy

Connectors run with the seller's own credentials and read only the account named in the command. The agent writes the pulled rows to project memory under `fds/<account>/`, which is local to the seller's project. Nothing pulled from a connector is sent to the public web or cited to the prospect; it informs the Interaction and Timing layers only.

The directory build ships only `generic.md`; the named maps above are in the repository's marketplace build. `generic.md` discovers any of those sources by what their fields mean.
