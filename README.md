# Magenta Studio

Responsive, dark media-post workspace with a Python launcher for macOS, Linux, and Windows. Run `python3 launch.py` (or `py launch.py` on Windows). No launcher dependencies are needed.

The public interface is available at https://nvberegovykh.github.io/Magenta/. It offers a local guest mode; project, resource, rules, and manual activity notes stay in the browser profile on that device. The Studio covers scenario and references, social previews, an editing brief, and post instructions. Dashboard & CRM keeps per-project channel/page/group/Discord resource profiles, moderation rules, reusable prompts, SEO notes, and manually entered activity. English, Russian, and French UI languages are available.

## @Magenta in ChatGPT

The personal MCP server and setup guide live in the [private Magenta-MCP repository](https://github.com/nvberegovykh/Magenta-MCP). ChatGPT can prepare localized post packages and platform-specific instructions; optional Higgsfield video requests use server-side credentials and require explicit cost confirmation.

## Current integration status

This is a connected UI prototype, not a complete social publishing backend. Resource activity is entered manually; moderation/SEO prompts are saved/copied but no bot runs on a platform. OAuth account linking, live analytics, scheduled publishing, and social posting adapters are not yet implemented. The website never accepts provider API keys. Set private provider credentials only in the local MCP server `.env` or a host secret manager. Do not commit secrets.

GitHub Pages publishes from `main` at the repository root. GitHub Actions is not required. The app has no user login; guest data is local to the browser and does not sync across devices.