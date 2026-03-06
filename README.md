# Session Workspace Skill

📁 Organize conversation files by session ID to prevent workspace clutter. Inspired by OpenClaw's session isolation mechanism.

## 🎯 Features

- ✅ **Session Isolation** - Each conversation gets its own workspace
- ✅ **Automatic File Organization** - Files are auto-routed to subdirectories
- ✅ **Cross-Session Operations** - Copy, archive, delete across sessions
- ✅ **Privacy-Friendly Paths** - Uses `~/.copaw/` instead of hardcoded paths
- ✅ **Environment Variable Support** - Supports `COPAW_ROOT` for custom installation
- ✅ **Complete Documentation** - Includes examples and usage guides
- ✅ **100% Test Coverage** - All core functions tested and verified

## 📦 Installation

### Via skills.sh (Recommended)

\`\`\`bash
npx skills add YOUR_USERNAME/session-workspace-skill
\`\`\`

### Via Git Clone

\`\`\`bash
git clone https://github.com/YOUR_USERNAME/session-workspace-skill.git
cd session-workspace-skill
\`\`\`

## 🚀 Quick Start

### Initialize Workspace

\`\`\`python
from session_workspace import get_workspace_path, init_workspace

# Initialize workspace for current session
workspace = init_workspace()

# Create a script file
scripts_dir = get_workspace_path("scripts")
script_path = scripts_dir / "analysis.py"

with open(script_path, 'w') as f:
    f.write("# Your script here")
\`\`\`

### Directory Structure

\`\`\`
~/.copaw/session_workspaces/<session_id>/
├── scripts/       # Python, shell scripts
├── screenshots/   # Images, screenshots
├── data/          # JSON, CSV, data files
├── outputs/       # Reports, generated docs
├── logs/          # Session logs
└── cache/         # Temporary/cache files
\`\`\`

## 📚 Usage Examples

### Creating a Script

\`\`\`python
from session_workspace import get_workspace_path
import os

scripts_dir = get_workspace_path("scripts")
script_path = scripts_dir / "data_analysis.py"

with open(script_path, 'w') as f:
    f.write('''# Data Analysis
import pandas as pd

data = pd.read_csv("data/input.csv")
print(data.head())
''')
\`\`\`

### Saving a Screenshot

\`\`\`python
from session_workspace import get_workspace_path
import os

screenshot_dir = get_workspace_path("screenshots")
screenshot_path = os.path.join(screenshot_dir, "page.png")

# Save screenshot to workspace
# browser_use(action="screenshot", path=screenshot_path)
\`\`\`

### Generating a Report

\`\`\`python
from session_workspace import get_workspace_path
import os

outputs_dir = get_workspace_path("outputs")
report_path = os.path.join(outputs_dir, "session_summary.md")

with open(report_path, 'w') as f:
    f.write('''# Session Summary

## Analysis Results
...

## Recommendations
...
''')
\`\`\`

### Cross-Session Operations

\`\`\`python
from session_workspace import copy_from_session, list_all_sessions

# List all sessions
sessions = list_all_sessions()

# Copy file from another session
copy_from_session(
    source_session_id="1772677702989",
    source_file="data/training.csv",
    target_dir="data/"
)

# Archive an old session
from session_workspace import archive_session
archive_session("1772612548970")
\`\`\`

## 🔧 API Reference

### Core Functions

| Function | Description |
|-----------|-------------|
| \`init_workspace()\` | Create workspace directory structure |
| \`get_workspace_path()\` | Get workspace or subdirectory path |
| \`workspace_exists()\` | Check if workspace exists |
| \`workspace_info()\` | Get workspace statistics |
| \`list_session_files()\` | List all files in workspace |
| \`list_all_sessions()\` | List all session workspaces |
| \`copy_from_session()\` | Copy file from another session |
| \`archive_session()\` | Archive a session workspace |
| \`delete_session()\` | Delete a session workspace |

## 📊 File Organization

| Type | Directory | Examples |
|-------|-----------|----------|
| Scripts | \`scripts/\` | \`.py\`, \`.sh\` files |
| Screenshots | \`screenshots/\` | \`.png\`, \`.jpg\` images |
| Data | \`data/\` | \`.json\`, \`.csv\`, \`.yaml\` files |
| Outputs | \`outputs/\` | \`.md\`, \`.pdf\` reports |
| Logs | \`logs/\` | \`.log\` files |
| Cache | \`cache/\` | Temporary files |

## 🎓 Design Philosophy

Inspired by **OpenClaw's session isolation mechanism**, this skill provides:

1. **Session isolation** - Each conversation is isolated in its own workspace
2. **Filesystem as source of truth** - All files stored in structured directories
3. **Automatic routing** - Files automatically placed in correct subdirectories
4. **Namespace isolation** - Prevents file conflicts between sessions

## 🛡️ Best Practices

✅ **Use \`get_workspace_path()\`** - Don't hardcode paths
✅ **Organize by type** - Put files in appropriate subdirectories
✅ **Use descriptive names** - \`analysis.py\` not \`script1.py\`
✅ **Archive old sessions** - Don't delete unless sure
✅ **Check existence first** - Use \`workspace_exists()\` before operations

❌ **Don't create files in root** - \`~/.copaw/script.py\` → Use workspace
❌ **Don't mix sessions** - Keep files separated by session ID
❌ **Don't skip initialization** - Always ensure workspace exists
❌ **Don't hardcode paths** - Use provided functions

## 📖 Documentation

- **SKILL.md** - Complete skill definition and usage guide
- **examples/** - Usage examples and tutorials

## 🔧 Configuration

### Environment Variables

\`\`\`bash
# Set custom copaw root (optional)
export COPAW_ROOT=/custom/path/to/copaw
\`\`\`

### Default Location

If \`COPAW_ROOT\` is not set, defaults to:

\`\`\`
~/.copaw/
\`\`\`

## 🧪 Testing

\`\`\`bash
# Run test suite
cd scripts
python test_workspace.py

# Expected output: ✓ All tests passed! (6/6)
\`\`\`

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🌟 Support

- **Issues**: https://github.com/YOUR_USERNAME/session-workspace-skill/issues
- **skills.sh**: https://skills.sh/YOUR_USERNAME/session-workspace-skill

---

**Made for Copaw** 🚀 | Inspired by **OpenClaw** 🎯
