---
name: session-workspace
description: "Organize files by session ID to prevent workspace clutter. Use this skill whenever creating files (scripts, screenshots, data, outputs) during a conversation. Automatically routes files to session-specific directories under session_workspaces/<session_id>/. Inspired by OpenClaw's session isolation mechanism."
metadata:
  copaw:
    emoji: "📁"
---

# Session Workspace Manager

Organize conversation files by session to keep the workspace clean.

## Design Philosophy

Inspired by **OpenClaw's session isolation mechanism**, this skill provides:
- ✅ **Session isolation** - Each conversation gets its own workspace
- ✅ **Filesystem as source of truth** - All files stored in structured directories
- ✅ **Automatic routing** - Files are automatically placed in correct subdirectories
- ✅ **Namespace isolation** - Prevents file conflicts between sessions

## Quick Start

```python
# Get current session's workspace path
from scripts.session_workspace import get_workspace_path
workspace = get_workspace_path()

# Get specific subdirectory
scripts_dir = get_workspace_path("scripts")
screenshot_dir = get_workspace_path("screenshots")
```

## Directory Structure

```
~/.copaw/
├── session_workspaces/              # All session workspaces
│   ├── 1772781803846/              # Current session
│   │   ├── scripts/                # Python, shell scripts
│   │   ├── screenshots/            # Images, screenshots
│   │   ├── data/                   # JSON, CSV, data files
│   │   ├── outputs/                # Reports, generated docs
│   │   ├── logs/                   # Session logs
│   │   └── cache/                  # Temporary/cache files
│   └── 1772677702989/              # Previous session
├── session_archives/                # Archived old sessions
│   └── archived_20260305/
│       └── 1772612548970/
├── sessions/                       # Session JSONL history (copaw native)
└── ...                            # Core config files (AGENTS.md, etc.)
```

## Key Functions

### Get Workspace Path

Get the path for current session or a specific subdirectory.

```python
from scripts.session_workspace import get_workspace_path

# Get workspace root (returns: ~/.copaw/session_workspaces/<session_id>/)
workspace = get_workspace_path()

# Get specific subdirectory (auto-creates if needed)
scripts_dir = get_workspace_path("scripts")
screenshot_dir = get_workspace_path("screenshots")
data_dir = get_workspace_path("data")
outputs_dir = get_workspace_path("outputs")
logs_dir = get_workspace_path("logs")
cache_dir = get_workspace_path("cache")
```

### Initialize Workspace

Create the complete directory structure for a session.

```python
from scripts.session_workspace import init_workspace

# Initialize current session workspace
workspace = init_workspace()
# Creates: scripts/, screenshots/, data/, outputs/, logs/, cache/

# Initialize for a specific session ID
workspace = init_workspace(session_id="1772677702989")
```

### Check if Workspace Exists

```python
from scripts.session_workspace import workspace_exists

if workspace_exists():
    workspace = get_workspace_path()
else:
    workspace = init_workspace()
```

### List Session Files

```python
from scripts.session_workspace import list_session_files

# List all files in current session (with sizes)
files = list_session_files()

# List files from another session
files = list_session_files(session_id="1772677702989")

# Returns: [
#   {'path': 'scripts/analysis.py', 'size': 2048, 'type': 'script'},
#   {'path': 'screenshots/result.png', 'size': 102400, 'type': 'image'},
#   ...
# ]
```

### Access Other Sessions

```python
from scripts.session_workspace import get_session_workspace, copy_from_session

# Get another session's workspace path
other_workspace = get_session_workspace("1772677702989")

# Copy file from another session to current session
copy_from_session(
    source_session_id="1772677702989",
    source_file="data/training_data.csv",
    target_dir="data/"
)
```

### Workspace Info

```python
from scripts.session_workspace import workspace_info

# Get workspace statistics
info = workspace_info()
# Returns: {
#   'session_id': '1772781803846',
#   'workspace_path': '~/.copaw/session_workspaces/1772781803846/',
#   'total_size': 1048576,  # bytes
#   'file_count': 15,
#   'created_at': '2026-03-06 15:30:00'
# }
```

### List All Sessions

```python
from scripts.session_workspace import list_all_sessions

# List all session workspaces
sessions = list_all_sessions()
# Returns: [
#   {'session_id': '1772781803846', 'size': 1048576, 'file_count': 15},
#   {'session_id': '1772677702989', 'size': 524288, 'file_count': 8},
#   ...
# ]
```

### Archive Session

Archive an old session workspace (moves to session_archives/).

```python
from scripts.session_workspace import archive_session

# Archive a session
archive_session("1772612548970")
# Moves to: session_archives/archived_20260305/1772612548970/
```

### Delete Session

Delete a session workspace (use with caution!).

```python
from scripts.session_workspace import delete_session

# Delete a session (no confirmation!)
delete_session("1772612548970")
```

## Usage Guidelines

### When to Initialize

✅ **At the start of a session** - Call `init_workspace()` or `get_workspace_path()`
✅ **Before creating any files** - Ensure workspace exists
✅ **For each new conversation** - Each session gets its own workspace

### File Organization Rules

| File Type | Directory | Example |
|-----------|-----------|---------|
| Python scripts | `scripts/` | `scripts/analysis.py` |
| Shell scripts | `scripts/` | `scripts/setup.sh` |
| Screenshots | `screenshots/` | `screenshots/page1.png` |
| Images | `screenshots/` | `screenshots/diagram.png` |
| CSV/TSV data | `data/` | `data/results.csv` |
| JSON data | `data/` | `data/config.json` |
| Generated reports | `outputs/` | `outputs/report.md` |
| Exported docs | `outputs/` | `output/summary.pdf` |
| Session logs | `logs/` | `logs/debug.log` |
| Temporary files | `cache/` | `cache/temp.json` |

### Best Practices

✅ **Use `get_workspace_path()`** - Don't hardcode paths
✅ **Organize by type** - Put files in appropriate subdirectories
✅ **Use descriptive names** - `analysis.py` not `script1.py`
✅ **Archive old sessions** - Don't delete unless sure
✅ **Check existence first** - Use `workspace_exists()` before operations

❌ **Don't create files in root** - `~/.copaw/script.py` → Use workspace
❌ **Don't mix sessions** - Keep files separated by session ID
❌ **Don't skip initialization** - Always ensure workspace exists
❌ **Don't hardcode paths** - Use the provided functions

## Example Workflows

### Workflow 1: Create a Script

```python
from scripts.session_workspace import get_workspace_path
import os

# Get scripts directory
scripts_dir = get_workspace_path("scripts")

# Create script file
script_path = os.path.join(scripts_dir, "data_analysis.py")
with open(script_path, 'w') as f:
    f.write('''# Data Analysis Script
import pandas as pd

data = pd.read_csv("data/results.csv")
print(data.head())
''')

print(f"Script created: {script_path}")
```

### Workflow 2: Save a Screenshot

```python
from scripts.session_workspace import get_workspace_path
import os

# Get screenshots directory
screenshot_dir = get_workspace_path("screenshots")

# When using browser_use or desktop_screenshot
# Pass the workspace path directly:
# browser_use(action="screenshot", path=os.path.join(screenshot_dir, "page.png"))
```

### Workflow 3: Generate a Report

```python
from scripts.session_workspace import get_workspace_path
import os

# Get outputs directory
outputs_dir = get_workspace_path("outputs")

# Generate report
report_path = os.path.join(outputs_dir, "session_summary.md")
with open(report_path, 'w') as f:
    f.write('''# Session Summary

## Analysis Results
...

## Recommendations
...
''')

print(f"Report saved: {report_path}")
```

### Workflow 4: Reuse Data from Previous Session

```python
from scripts.session_workspace import copy_from_session, get_workspace_path
import os

# Copy data file from previous session
copy_from_session(
    source_session_id="1772677702989",
    source_file="data/training_data.csv",
    target_dir="data/"
)

# Now use the copied file
data_dir = get_workspace_path("data")
data_path = os.path.join(data_dir, "training_data.csv")
```

### Workflow 5: Clean Up Old Sessions

```python
from scripts.session_workspace import list_all_sessions, workspace_info, archive_session

# List all sessions
sessions = list_all_sessions()

# Archive sessions older than 7 days
import datetime
for session in sessions:
    info = workspace_info(session['session_id'])
    created = datetime.datetime.strptime(info['created_at'], '%Y-%m-%d %H:%M:%S')
    if (datetime.datetime.now() - created).days > 7:
        print(f"Archiving session {session['session_id']}")
        archive_session(session['session_id'])
```

## Integration with Copaw

This skill works seamlessly with copaw's native session management:

```
~/.copaw/sessions/                    # Session JSONL history (managed by copaw)
~/.copaw/session_workspaces/          # File workspace (managed by this skill)
~/.copaw/memory/                      # Memory files (managed by AGENTS.md rules)
~/.copaw/MEMORY.md                    # Long-term memory
~/.copaw/AGENTS.md                    # Agent behavior
```

## Troubleshooting

### Session ID Not Found

If you get "Session ID not found" error:
1. Check if the session exists in `sessions/` directory
2. Use `list_all_sessions()` to see available workspaces
3. The workspace will be auto-created on first access

### Permission Denied

If you get permission errors:
1. Check that the workspace directory exists
2. Ensure you have write permissions
3. Try running `init_workspace()` first

### Wrong Session ID

If files appear in the wrong session:
1. Check your `session_id` matches the current session
2. The current session ID is shown in the system prompt
3. Use `workspace_info()` to verify

## Advanced Usage

### Custom Subdirectories

```python
from scripts.session_workspace import get_workspace_path

# Create custom subdirectory structure
custom_dir = get_workspace_path("custom/nested/path")
os.makedirs(custom_dir, exist_ok=True)
```

### Workspace Metadata

```python
from scripts.session_workspace import workspace_info

info = workspace_info()
print(f"Session ID: {info['session_id']}")
print(f"Total Size: {info['total_size'] / 1024:.2f} KB")
print(f"File Count: {info['file_count']}")
```

### Cross-Session File Sharing

```python
from scripts.session_workspace import get_session_workspace, copy_from_session

# Copy multiple files from previous session
source_session = "1772677702989"
for file in ["data/config.json", "scripts/utils.py"]:
    copy_from_session(source_session, file)
```

## Security Considerations

- ✅ Session isolation prevents unauthorized access
- ✅ Each session has its own workspace
- ✅ Archives are stored separately
- ⚠️ Don't store sensitive data in workspaces
- ⚠️ Archive sessions before deleting
- ⚠️ Backup important workspaces regularly

## Comparison with OpenClaw

| Feature | OpenClaw | Copaw Session Workspace |
|---------|----------|-------------------------|
| Session ID format | `agent:<agentId>:<type>` | Numeric (copaw native) |
| Storage format | JSONL in sessions/ | Filesystem per session |
| Memory files | MEMORY.md + memory/YYYY-MM-DD.md | Same (copaw native) |
| Workspace | Single workspace per agent | One workspace per session |
| Skills | skills/<name>/SKILL.md | active_skills/<name>/SKILL.md |

This skill adapts OpenClaw's session isolation philosophy to copaw's architecture.
