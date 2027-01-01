#!/usr/bin/env python3
"""Generate PROJECT_STATUS.md from GitHub repository metadata and the triggering event."""
from __future__ import annotations

import base64
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API = "https://api.github.com"
REPO = os.getenv("GITHUB_REPOSITORY", "")
TOKEN = os.getenv("GITHUB_TOKEN", "")
EVENT_NAME = os.getenv("GITHUB_EVENT_NAME", "unknown")
ACTOR = os.getenv("GITHUB_ACTOR", "unknown")
REF = os.getenv("GITHUB_REF", "")
SHA = os.getenv("GITHUB_SHA", "")
RUN_ID = os.getenv("GITHUB_RUN_ID", "")
RUN_ATTEMPT = os.getenv("GITHUB_RUN_ATTEMPT", "1")
EVENT_PATH = os.getenv("GITHUB_EVENT_PATH", "")
START = "<!-- PROJECT_STATUS_DATA_START -->"
END = "<!-- PROJECT_STATUS_DATA_END -->"


def request(method: str, path: str, body: dict | None = None):
    if not REPO or not TOKEN:
        raise RuntimeError("GITHUB_REPOSITORY and GITHUB_TOKEN are required")
    data = None if body is None else json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        f"{API}/{path.lstrip('/')}",
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {TOKEN}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "repository-project-status",
            **({"Content-Type": "application/json"} if data is not None else {}),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            raw = response.read()
            return json.loads(raw.decode("utf-8")) if raw else None
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        if exc.code == 409 and method == "PUT":
            return {"_conflict": True}
        detail = exc.read().decode("utf-8", "replace")
        raise RuntimeError(f"GitHub API {method} {path} returned {exc.code}: {detail}") from exc


def clean(value, limit=200):
    value = re.sub(r"\s+", " ", str(value or "")).strip().replace("|", "\\|")
    return value[:limit] + ("…" if len(value) > limit else "")


def event_data():
    if EVENT_PATH:
        try:
            with open(EVENT_PATH, encoding="utf-8") as source:
                value = json.load(source)
            return value if isinstance(value, dict) else {}
        except (OSError, json.JSONDecodeError):
            pass
    return {}


def event_summary(event):
    action = event.get("action", "")
    if EVENT_NAME == "push":
        return f"Push to {event.get('ref', REF)} ({len(event.get('commits') or [])} commit(s))"
    if EVENT_NAME == "pull_request":
        pr = event.get("pull_request") or {}
        return f"PR #{pr.get('number', '?')} {action}: {clean(pr.get('title'))}"
    if EVENT_NAME == "release":
        rel = event.get("release") or {}
        return f"Release {action}: {rel.get('tag_name', 'unknown tag')}"
    if EVENT_NAME == "workflow_run":
        run = event.get("workflow_run") or {}
        return f"Workflow {clean(run.get('name'))}: {run.get('conclusion') or run.get('status')}"
    if EVENT_NAME == "issues":
        issue = event.get("issue") or {}
        return f"Issue #{issue.get('number', '?')} {action}: {clean(issue.get('title'))}"
    if EVENT_NAME == "issue_comment":
        issue = event.get("issue") or {}
        return f"Comment {action} on issue/PR #{issue.get('number', '?')}"
    if EVENT_NAME in {"create", "delete"}:
        return f"{action or EVENT_NAME}: {event.get('ref_type')} {event.get('ref')}"
    if EVENT_NAME == "schedule":
        return "Scheduled status refresh"
    if EVENT_NAME == "workflow_dispatch":
        return "Manual status refresh"
    return f"{EVENT_NAME} {action}".strip()


def history_from(markdown):
    match = re.search(re.escape(START) + r"(.*?)" + re.escape(END), markdown, re.S)
    if not match:
        return []
    try:
        parsed = json.loads(match.group(1).strip())
        events = parsed.get("events", [])
        return events if isinstance(events, list) else []
    except json.JSONDecodeError:
        return []


def current_status(branch):
    query = urllib.parse.urlencode({"ref": branch})
    item = request("GET", f"repos/{REPO}/contents/PROJECT_STATUS.md?{query}")
    if not item or item.get("encoding") != "base64":
        return "", None
    raw = base64.b64decode(item.get("content", ""))
    return raw.decode("utf-8"), item.get("sha")


def read_version_file(branch):
    query = urllib.parse.urlencode({"ref": branch})
    item = request("GET", f"repos/{REPO}/contents/version.txt?{query}")
    if not item or item.get("encoding") != "base64":
        return ""
    try:
        return base64.b64decode(item.get("content", "")).decode("utf-8").strip()
    except (ValueError, UnicodeDecodeError):
        return ""


def build_markdown(repo, releases, tags, pulls, runs, history, commit, version_file, stamp):
    release = next((r for r in releases if r.get("published_at") and not r.get("draft")), None)
    release_or_tag = (release or {}).get("tag_name") or ((tags or [{}])[0].get("name"))
    version = release_or_tag or (f"{version_file} (unreleased)" if version_file else "No release/tag yet")
    if release:
        release_cell = f"[{clean(release.get('name') or release.get('tag_name'))}]({release.get('html_url', '')})"
        release_date = release.get("published_at", "—")
    else:
        release_cell, release_date = "No published GitHub Release", "—"
    subject = clean((commit.get("commit") or {}).get("message", "").splitlines()[0]) if commit else "—"
    latest_run = next(
        (r for r in runs if r.get("name") not in {"Project Status Auto Update", "Release Please"} and str(r.get("id")) != RUN_ID),
        None,
    )
    ci = "No workflow runs yet"
    ci_date = "—"
    if latest_run:
        ci = f"[{clean(latest_run.get('name'))}]({latest_run.get('html_url', '')}) — {latest_run.get('conclusion') or latest_run.get('status')}"
        ci_date = latest_run.get("updated_at") or latest_run.get("created_at") or "—"

    lines = [
        f"# Project Status — {clean(repo.get('name'))}",
        "",
        "> Automatically generated from GitHub. Do not edit this file manually.",
        "",
        "## Live snapshot",
        "",
        "| Field | Detected value |",
        "|---|---|",
        f"| Repository | [{repo.get('full_name')}]({repo.get('html_url')}) |",
        f"| Default branch | {clean(repo.get('default_branch'))} |",
        f"| Current project version | **{clean(version)}** |",
        f"| Latest published release | {release_cell} |",
        f"| Release date | {clean(release_date)} |",
        f"| Last repository push | {clean(repo.get('pushed_at'))} |",
        f"| Trigger commit | {clean(SHA[:12] if SHA else '—')} |",
        f"| Trigger commit subject | {subject} |",
        f"| Open pull requests | {len(pulls)} |",
        f"| Latest CI result | {ci} |",
        f"| Latest CI update | {clean(ci_date)} |",
        f"| Snapshot generated (UTC) | {stamp} |",
        "",
        "## Open pull requests",
        "",
    ]
    if pulls:
        lines.extend(
            f"- [#{p.get('number')} — {clean(p.get('title'))}]({p.get('html_url', '')})"
            for p in pulls[:15]
        )
    else:
        lines.append("- None.")

    lines.extend(["", "## Recent events", ""])
    if history:
        lines.extend(
            f"- **{clean(e.get('at'))}** — {clean(e.get('type'))} / {clean(e.get('actor'))}: {clean(e.get('summary'))}"
            for e in reversed(history[-25:])
        )
    else:
        lines.append("- No events recorded.")

    lines.extend([
        "",
        "## Version and event automation",
        "",
        "- Published Git tags and GitHub Releases are the source of truth for shipped versions.",
        "- Before the first release, version.txt is shown as an unreleased development version.",
        "- Push, PR, release, issue, comment, branch/tag, and completed-workflow events refresh this file.",
        "- A daily scheduled refresh is a fallback if an event was missed.",
        "- The status updater excludes its own workflow run to avoid self-reporting.",
        "",
        START,
        json.dumps({"events": history[-30:]}, ensure_ascii=False, separators=(",", ":")),
        END,
        "",
    ])
    return "\n".join(lines)


def main():
    event = event_data()
    repo = request("GET", f"repos/{REPO}")
    if not repo:
        raise RuntimeError(f"Repository not found: {REPO}")
    branch = repo.get("default_branch") or "main"
    event_key = f"{RUN_ID}:{RUN_ATTEMPT}" if RUN_ID else f"{EVENT_NAME}:{SHA}:{REF}"
    event_record = {
        "key": event_key,
        "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "type": EVENT_NAME,
        "actor": ACTOR,
        "ref": REF,
        "commit": SHA[:12] if SHA else "",
        "summary": event_summary(event),
    }

    # Independent event runs may overlap. Re-read the latest file and retry
    # optimistic updates so two simultaneous events are both retained.
    for attempt in range(8):
        old_text, old_sha = current_status(branch)
        history = history_from(old_text)
        if not any(item.get("key") == event_key for item in history):
            history.append(event_record)
        history.sort(key=lambda item: item.get('at', ''))
        history = history[-30:]

        releases = request("GET", f"repos/{REPO}/releases?per_page=20") or []
        tags = request("GET", f"repos/{REPO}/tags?per_page=20") or []
        pulls = request("GET", f"repos/{REPO}/pulls?state=open&per_page=100") or []
        run_list = request("GET", f"repos/{REPO}/actions/runs?per_page=30") or {}
        runs = run_list.get("workflow_runs", []) if isinstance(run_list, dict) else []
        commit = request("GET", f"repos/{REPO}/commits/{urllib.parse.quote(SHA, safe='')}") if SHA else None
        version_file = read_version_file(branch)
        stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        markdown = build_markdown(repo, releases, tags, pulls, runs, history, commit, version_file, stamp)
        if markdown == old_text:
            print("Project status is already current.")
            return

        body = {
            "message": "chore(status): refresh automatically generated project status",
            "content": base64.b64encode(markdown.encode("utf-8")).decode("ascii"),
            "branch": branch,
        }
        if old_sha:
            body["sha"] = old_sha
        result = request("PUT", f"repos/{REPO}/contents/PROJECT_STATUS.md", body)
        if result and result.get("_conflict"):
            print(f"Concurrent status update detected; retry {attempt + 1}/8.")
            time.sleep(min(0.25 * (attempt + 1), 2.0))
            continue
        if not result or not result.get("commit"):
            raise RuntimeError("GitHub did not confirm the PROJECT_STATUS.md update.")
        print(f"Updated PROJECT_STATUS.md on {branch}; commit {result['commit']['sha']}")
        return

    raise RuntimeError("Could not update PROJECT_STATUS.md after 8 concurrent-write retries.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Project status update failed: {exc}", file=sys.stderr)
        raise

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Project status update failed: {exc}", file=sys.stderr)
        raise
