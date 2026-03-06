#!/usr/bin/env python3
"""
Session Workspace Manager for Copaw
Inspired by OpenClaw's session isolation mechanism
"""

import os
import json
import shutil
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List, Any


# Constants
# Get copaw root directory from environment variable or default to ~/.copaw
COBAW_ROOT = Path(os.getenv('COPAW_ROOT', Path.home() / ".copaw"))
SESSION_WORKSPACES_ROOT = COBAW_ROOT / "session_workspaces"
SESSION_ARCHIVES_ROOT = COBAW_ROOT / "session_archives"
SESSIONS_DIR = COBAW_ROOT / "sessions"

# Default subdirectories for each workspace
DEFAULT_SUBDIRS = ["scripts", "screenshots", "data", "outputs", "logs", "cache"]


def get_session_id_from_environment() -> str:
    """
    Try to get session ID from environment or current context.
    This is a placeholder - in actual copaw usage, session_id should be provided.
    """
    # In real copaw, this would come from system prompt or environment
    # For now, we'll try to detect from sessions directory
    if not SESSIONS_DIR.exists():
        raise RuntimeError("Sessions directory not found")

    # Get most recent session
    sessions = list(SESSIONS_DIR.glob("*.json"))
    if sessions:
        # Extract session ID from filename
        # Format: default_1772781803846.json -> 1772781803846
        latest = max(sessions, key=lambda p: p.stat().st_mtime)
        session_id = latest.stem.split("_")[-1]
        return session_id

    raise RuntimeError("No sessions found in sessions directory")


def get_workspace_path(subdir: Optional[str] = None, session_id: Optional[str] = None) -> Path:
    """
    Get the workspace path for current or specified session.

    Args:
        subdir: Optional subdirectory name (scripts, screenshots, etc.)
        session_id: Optional session ID (uses current session if not provided)

    Returns:
        Path object to the workspace or subdirectory

    Example:
        workspace = get_workspace_path()
        scripts_dir = get_workspace_path("scripts")
    """
    if session_id is None:
        session_id = get_session_id_from_environment()

    workspace_path = SESSION_WORKSPACES_ROOT / session_id

    if subdir:
        return workspace_path / subdir

    return workspace_path


def init_workspace(session_id: Optional[str] = None) -> Path:
    """
    Initialize a workspace directory structure for a session.

    Args:
        session_id: Optional session ID (uses current session if not provided)

    Returns:
        Path object to the created workspace

    Example:
        workspace = init_workspace()
    """
    if session_id is None:
        session_id = get_session_id_from_environment()

    workspace_path = SESSION_WORKSPACES_ROOT / session_id

    # Create workspace root
    workspace_path.mkdir(parents=True, exist_ok=True)

    # Create subdirectories
    for subdir in DEFAULT_SUBDIRS:
        (workspace_path / subdir).mkdir(exist_ok=True)

    # Create .session_info file
    info_file = workspace_path / ".session_info.json"
    if not info_file.exists():
        info = {
            "session_id": session_id,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "created_by": "session-workspace-skill",
            "version": "1.0"
        }
        with open(info_file, "w", encoding="utf-8") as f:
            json.dump(info, f, indent=2, ensure_ascii=False)

    return workspace_path


def workspace_exists(session_id: Optional[str] = None) -> bool:
    """
    Check if a workspace exists for a session.

    Args:
        session_id: Optional session ID (uses current session if not provided)

    Returns:
        True if workspace exists, False otherwise
    """
    if session_id is None:
        session_id = get_session_id_from_environment()

    workspace_path = SESSION_WORKSPACES_ROOT / session_id
    return workspace_path.exists() and workspace_path.is_dir()


def workspace_info(session_id: Optional[str] = None) -> Dict[str, Any]:
    """
    Get information about a workspace.

    Args:
        session_id: Optional session ID (uses current session if not provided)

    Returns:
        Dictionary with workspace information:
        - session_id: Session ID
        - workspace_path: Full path to workspace
        - total_size: Total size in bytes
        - file_count: Number of files
        - created_at: Creation timestamp
        - subdirs: List of subdirectories
    """
    if session_id is None:
        session_id = get_session_id_from_environment()

    workspace_path = SESSION_WORKSPACES_ROOT / session_id

    if not workspace_path.exists():
        raise RuntimeError(f"Workspace not found for session {session_id}")

    # Calculate total size and file count
    total_size = 0
    file_count = 0
    subdirs = []

    for root, dirs, files in os.walk(workspace_path):
        # Skip hidden files and directories
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        files = [f for f in files if not f.startswith(".")]

        for file in files:
            file_path = os.path.join(root, file)
            total_size += os.path.getsize(file_path)
            file_count += 1

        subdirs.extend([os.path.basename(d) for d in dirs])

    # Read .session_info if exists
    created_at = None
    info_file = workspace_path / ".session_info.json"
    if info_file.exists():
        with open(info_file, "r", encoding="utf-8") as f:
            info = json.load(f)
            created_at = info.get("created_at")

    return {
        "session_id": session_id,
        "workspace_path": str(workspace_path),
        "total_size": total_size,
        "file_count": file_count,
        "created_at": created_at,
        "subdirs": list(set(subdirs))
    }


def list_session_files(session_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    List all files in a session workspace.

    Args:
        session_id: Optional session ID (uses current session if not provided)

    Returns:
        List of dictionaries with file information:
        - path: Relative path from workspace root
        - size: File size in bytes
        - type: File type (script, image, data, etc.)
    """
    if session_id is None:
        session_id = get_session_id_from_environment()

    workspace_path = SESSION_WORKSPACES_ROOT / session_id

    if not workspace_path.exists():
        return []

    files = []

    for root, dirs, filenames in os.walk(workspace_path):
        # Skip hidden files and directories
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        filenames = [f for f in filenames if not f.startswith(".")]

        for filename in filenames:
            file_path = os.path.join(root, filename)
            rel_path = os.path.relpath(file_path, workspace_path)
            size = os.path.getsize(file_path)

            # Determine file type based on extension and directory
            file_type = "unknown"
            ext = os.path.splitext(filename)[1].lower()

            if "scripts" in rel_path:
                file_type = "script"
            elif "screenshots" in rel_path:
                file_type = "image"
            elif "data" in rel_path:
                file_type = "data"
            elif "outputs" in rel_path:
                file_type = "output"
            elif "logs" in rel_path:
                file_type = "log"

            # Override by extension
            if ext in [".py", ".sh", ".bash"]:
                file_type = "script"
            elif ext in [".png", ".jpg", ".jpeg", ".gif", ".webp"]:
                file_type = "image"
            elif ext in [".json", ".csv", ".tsv", ".xml", ".yaml", ".yml"]:
                file_type = "data"
            elif ext in [".md", ".txt"]:
                file_type = "document"

            files.append({
                "path": rel_path,
                "size": size,
                "type": file_type
            })

    # Sort by path
    files.sort(key=lambda x: x["path"])

    return files


def list_all_sessions() -> List[Dict[str, Any]]:
    """
    List all session workspaces.

    Returns:
        List of dictionaries with session information:
        - session_id: Session ID
        - size: Total size in bytes
        - file_count: Number of files
    """
    if not SESSION_WORKSPACES_ROOT.exists():
        return []

    sessions = []

    for session_dir in SESSION_WORKSPACES_ROOT.iterdir():
        if not session_dir.is_dir():
            continue

        try:
            info = workspace_info(session_dir.name)
            sessions.append({
                "session_id": info["session_id"],
                "size": info["total_size"],
                "file_count": info["file_count"]
            })
        except Exception:
            # Skip workspaces that can't be read
            continue

    # Sort by session_id (most recent first)
    sessions.sort(key=lambda x: x["session_id"], reverse=True)

    return sessions


def get_session_workspace(session_id: str) -> Path:
    """
    Get the workspace path for a specific session.

    Args:
        session_id: Session ID

    Returns:
        Path object to the workspace

    Raises:
        RuntimeError if workspace doesn't exist
    """
    workspace_path = SESSION_WORKSPACES_ROOT / session_id

    if not workspace_path.exists():
        raise RuntimeError(f"Workspace not found for session {session_id}")

    return workspace_path


def copy_from_session(
    source_session_id: str,
    source_file: str,
    target_dir: Optional[str] = None,
    target_session_id: Optional[str] = None,
    overwrite: bool = False
) -> Path:
    """
    Copy a file from another session to current session.

    Args:
        source_session_id: Source session ID
        source_file: Relative path of file in source workspace
        target_dir: Optional target subdirectory (e.g., "data/")
        target_session_id: Optional target session ID (uses current if not provided)
        overwrite: Whether to overwrite existing files

    Returns:
        Path object to the copied file

    Example:
        copy_from_session("1772677702989", "data/training.csv", "data/")
    """
    # Get source workspace
    source_workspace = get_session_workspace(source_session_id)
    source_path = source_workspace / source_file

    if not source_path.exists():
        raise RuntimeError(f"Source file not found: {source_path}")

    # Get target workspace
    target_workspace = get_session_workspace(target_session_id)
    target_path = target_workspace

    if target_dir:
        target_path = target_workspace / target_dir
        target_path.mkdir(parents=True, exist_ok=True)

    # Copy file
    dest_path = target_path / os.path.basename(source_file)

    if dest_path.exists() and not overwrite:
        raise RuntimeError(f"Target file already exists: {dest_path}")

    shutil.copy2(source_path, dest_path)

    return dest_path


def archive_session(
    session_id: str,
    archive_name: Optional[str] = None
) -> Path:
    """
    Archive a session workspace by moving it to session_archives/.

    Args:
        session_id: Session ID to archive
        archive_name: Optional custom archive name (defaults to date-based)

    Returns:
        Path object to the archived workspace

    Example:
        archive_session("1772612548970")
    """
    source_workspace = get_session_workspace(session_id)

    # Create archive directory if needed
    if not SESSION_ARCHIVES_ROOT.exists():
        SESSION_ARCHIVES_ROOT.mkdir(parents=True, exist_ok=True)

    # Generate archive name if not provided
    if archive_name is None:
        archive_name = datetime.now().strftime("archived_%Y%m%d")

    archive_dir = SESSION_ARCHIVES_ROOT / archive_name
    archive_dir.mkdir(exist_ok=True)

    # Move workspace to archive
    dest_path = archive_dir / session_id

    if dest_path.exists():
        # Add timestamp to avoid conflict
        timestamp = datetime.now().strftime("%H%M%S")
        dest_path = archive_dir / f"{session_id}_{timestamp}"

    shutil.move(str(source_workspace), str(dest_path))

    return dest_path


def delete_session(session_id: str) -> None:
    """
    Delete a session workspace permanently.

    ⚠️ WARNING: This operation cannot be undone!

    Args:
        session_id: Session ID to delete

    Example:
        delete_session("1772612548970")
    """
    workspace_path = get_session_workspace(session_id)

    # Safety check - require confirmation
    print(f"⚠️  WARNING: About to delete workspace: {workspace_path}")
    print(f"   Session ID: {session_id}")
    print(f"   Files will be permanently deleted!")

    # For automated use, we skip interactive confirmation
    # But in interactive mode, you'd want to confirm
    shutil.rmtree(workspace_path)


def format_size(size_bytes: int) -> str:
    """
    Format file size in human-readable format.

    Args:
        size_bytes: Size in bytes

    Returns:
        Formatted string (e.g., "1.5 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


def print_workspace_summary(session_id: Optional[str] = None):
    """
    Print a formatted summary of a workspace.

    Args:
        session_id: Optional session ID (uses current if not provided)
    """
    info = workspace_info(session_id)
    files = list_session_files(info["session_id"])

    print(f"\n{'='*60}")
    print(f"Session Workspace Summary")
    print(f"{'='*60}")
    print(f"Session ID:  {info['session_id']}")
    print(f"Workspace:   {info['workspace_path']}")
    print(f"Created:     {info['created_at'] or 'Unknown'}")
    print(f"Total Size:  {format_size(info['total_size'])}")
    print(f"File Count:  {info['file_count']}")
    print(f"\nFiles:")
    print(f"{'-'*60}")

    for file in files:
        size_str = format_size(file['size'])
        print(f"  {file['path']:40s} {size_str:>10s}  [{file['type']}]")

    print(f"{'='*60}\n")


def print_all_sessions_summary():
    """
    Print a formatted summary of all session workspaces.
    """
    sessions = list_all_sessions()

    if not sessions:
        print("\nNo session workspaces found.\n")
        return

    print(f"\n{'='*80}")
    print(f"All Session Workspaces ({len(sessions)} total)")
    print(f"{'='*80}")
    print(f"{'Session ID':<20} {'Size':>12} {'Files':>10}")
    print(f"{'-'*80}")

    for session in sessions:
        size_str = format_size(session['size'])
        print(f"{session['session_id']:<20} {size_str:>12} {session['file_count']:>10}")

    print(f"{'='*80}\n")


if __name__ == "__main__":
    # Test mode
    import sys

    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "list":
            print_all_sessions_summary()

        elif command == "info":
            session_id = sys.argv[2] if len(sys.argv) > 2 else None
            print_workspace_summary(session_id)

        elif command == "init":
            session_id = sys.argv[2] if len(sys.argv) > 2 else None
            workspace = init_workspace(session_id)
            print(f"Workspace initialized: {workspace}")

        elif command == "exists":
            session_id = sys.argv[2] if len(sys.argv) > 2 else None
            exists = workspace_exists(session_id)
            print(f"Workspace exists: {exists}")

        else:
            print(f"Unknown command: {command}")
            print("Available commands: list, info, init, exists")
    else:
        print_all_sessions_summary()
