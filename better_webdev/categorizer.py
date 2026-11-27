"""Two-dimensional categorization engine for AI agent components."""

from __future__ import annotations

from typing import List, Tuple

COMPONENT_TYPES = [
    "skill",
    "mcp_server",
    "plugin",
    "tool",
    "command",
    "workflow",
    "rule",
    "agent",
    "hook",
    "supporting_resource",
]

TYPE_PLURALS = {
    "skill": "skills",
    "mcp_server": "mcp-servers",
    "plugin": "plugins",
    "tool": "tools",
    "command": "commands",
    "workflow": "workflows",
    "rule": "rules",
    "agent": "agents",
    "hook": "hooks",
    "supporting_resource": "resources",
}

CATEGORY_RULES: List[Tuple[str, List[str]]] = [
    ("Frontend Development", ["frontend", "react", "vue", "angular", "next", "tailwind", "daisyui", "css", "html", "shadcn", "scroll-craft", "modern-web"]),
    ("UI/UX Design", ["ui", "ux", "design", "impeccable", "typography", "color", "layout", "accessibility", "brand", "figma", "icon", "lucide", "anatomy", "style-sampling", "generative_ui"]),
    ("Animation & Motion", ["animation", "motion", "gsap", "framer", "pixelfx", "hyperframes", "video", "media-use"]),
    ("Graphics & 3D", ["3d", "shader", "webgpu", "webgl", "three", "diorama", "blender", "spatial", "xr", "unreal", "unity", "godot", "roblox", "technical-artist"]),
    ("Cybersecurity", ["security", "bug-hunter", "pentest", "vuln", "xss", "jwt", "cors", "crlf", "sast", "threat", "incident", "compliance", "audit", "credential", "secrets"]),
    ("Reverse Engineering", ["reverse", "rea", "binary", "frida", "rizin", "gdb", "macho", "apk", "wasm", "decompile", "ghidra", "jeb"]),
    ("SEO & Marketing", ["seo", "marketing", "growth", "social", "tiktok", "instagram", "reddit", "twitter", "linkedin", "xiaohongshu", "douyin", "weibo", "kuaishou", "outbound", "ad-creative", "ppc", "app-store"]),
    ("AI Agent Development", ["agent", "mcp", "prompt", "swarm", "subagent", "skill", "llm", "rag", "post-training", "pomerado", "agy-", "antigravity"]),
    ("Machine Learning & AI", ["ml", "geoai", "model-qa", "ai-engineer", "data-remediation"]),
    ("Testing & Quality Assurance", ["test", "tdd", "qa", "playwright", "verify", "evidence-collector", "reality-checker", "debugging", "eval"]),
    ("Database Engineering", ["database", "postgres", "supabase", "sql", "gaussdb"]),
    ("DevOps & Infrastructure", ["devops", "sre", "git", "worktree", "ci", "vercel", "platform-engineer", "vm205", "network-engineer", "terminal"]),
    ("Cloud Computing", ["cloud", "aws", "azure", "gcp", "serverless"]),
    ("Mobile Development", ["mobile", "ios", "android", "flutter", "visionos", "macos"]),
    ("IoT & Embedded Systems", ["embedded", "firmware", "iot", "altium", "pcb", "hardware", "electrical"]),
    ("Research & Browser Automation", ["browser", "research", "desktop-touch", "web-gis", "gis", "cartography", "geoprocessing", "geographer"]),
    ("Writing & Documentation", ["writing", "copywriting", "slop", "humanizer", "document", "book", "ppt", "meeting-notes", "resume", "technical-writer", "grant"]),
    ("Software Engineering", ["software", "architect", "code", "refactor", "rust", "karpathy", "ponytail", "superpowers", "domain-modeling", "implement", "pr", "lsp", "cms", "drupal", "wordpress", "salesforce", "filament", "orgscript"]),
    ("Backend Development", ["backend", "api", "graphql", "payments", "identity-access"]),
    ("Data Science", ["data", "analytics", "statistician", "experiment", "consolidation"]),
    ("Business & Strategy", ["business", "finance", "sales", "legal", "hr", "consulting", "strategy", "product-manager", "sprint", "project-manager", "chief-of-staff", "account", "pricing", "tax"]),
    ("Productivity & Automation", ["productivity", "workflow", "automation", "afk", "handoff", "grill", "teach", "coach", "mentor", "loop", "session-logger", "conversations"]),
]


def classify_component(name: str, description: str, comp_type: str, source_hint: str = "") -> Tuple[str, List[str]]:
    """Return (primary_category, tags) for a component using deterministic keyword matching."""
    haystack = f"{name} {description} {source_hint}".lower()
    matched: List[str] = []

    for category, keywords in CATEGORY_RULES:
        for kw in keywords:
            if kw in haystack:
                if category not in matched:
                    matched.append(category)
                break

    if not matched:
        if comp_type == "mcp_server":
            matched.append("AI Agent Development")
        elif comp_type == "rule":
            matched.append("Software Engineering")
        else:
            matched.append("Other Specialized Tools")

    primary = matched[0]
    tags = sorted(set([comp_type] + matched))
    return primary, tags
