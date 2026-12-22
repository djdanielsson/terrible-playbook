# Deployment workflow interaction fixture

This is a single project with three plays and a local role. The first play combines several questionable choices in one workflow. The second play uses corresponding controls under the same scan. The third provides a separate role context. Run an APME assessment only.

| Task | Findings expected from intent | Cross check |
| --- | --- | --- |
| fetch the input fixture | L025, L026, R106, R118 | The resolved sample is HTTP but the literal module input is a template. Require R104 only if the selected assessment can establish the source scheme. |
| Render configuration using inline Jinja | L021, L071, L072 | Missing mode and backup each remain attributable to the copy task. |
| Run an unnecessarily complex shell task | L007, L013 | The simpler action recommendation and change detection advisory can coexist. |
| Report unexpected change immediately | L014, L015, L051, L067 | Both the guard and debug message are problematic. A single task can receive multiple findings. |
| Display the fixture password | L067, L110 | The value is a synthetic placeholder. The sensitive variable name is the test input. |
| Remove a parameter selected report | R115 | A deletion with a variable target should receive the deletion advisory. A generic file operation advisory can also be valid. |
| Fetch a pinned fixture URL | R118 | External transfer still deserves an audit advisory. L026 and R106 should be clean at this task. |
| Render a separate template with an explicit mode | Clean for L021, L071, L072 and L082 | The location, render strategy and mode are explicit. |
| Run the command without invoking a shell | Clean for L007 and L013 | The command is an argument vector with explicit change behavior. |
| Record a protected fixture marker | Clean for L067 and L110 | Uses debug verbosity and effective no_log. |
| Remove a known fixture artifact | Clean for R115 | The task removes a fixed path. |
| Run the fixed status role | Clean for L027, L066 and L077 | The role is in a separate roles-only play with metadata and a main argument spec. |

Additional findings may be meaningful. Cross check the per rule case table before treating them as regressions. Compare the assessment before fixes with the normal CLI report and proposed diffs if checking how multiple fixes affect one task.
