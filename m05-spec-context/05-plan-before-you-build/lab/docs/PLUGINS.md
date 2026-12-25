# Plugins

Tally is used by other projects. The following imports are part of Tally's **public API** and must keep working (same names, same signatures):

| Import | Used by |
|---|---|
| `from tally.balances import balances, total_owed` | the CLI and the web front end |
| `from tally.balances import legacy_net` | the `tally-report` plugin, which lives in a **separate repository** |

If you change or remove any of them, the plugins break at import time. Nothing in *this* repository calls `legacy_net`, and it has no tests here, because the plugin's own tests cover it.
