# Magenta Studio

A responsive browser based media post workspace with a Python launcher for macOS, Linux, and Windows. Start it with python3 launch.py. On Windows, use py launch.py if python3 is not available. No dependencies are needed.

The local server binds only to 127.0.0.1 and chooses an available port. Keep the terminal open while using the app.

The static interface can also be published on GitHub Pages. See .github/workflows/pages.yml. Project text and destination selections are stored in browser local storage. Connector key fields are session only. Guest mode requires no account.

## Current limits

This is a usable UI prototype, not a connected publishing backend. AI generation, rendered video, and platform posting are not wired up. Provider keys alone do not enable requests; a secure server side relay and each platform's supported OAuth/API integration are required. Never commit API secrets to this repository or GitHub Pages. Public Pages sites cannot safely hold private tokens or manage private social accounts.

## GitHub Pages

Push this directory as a repository root and enable GitHub Actions as the Pages source in repository Settings → Pages. The workflow publishes the static UI on pushes to main. For public access, use a dedicated public interface repository; keep private credentials and account management in a separately secured backend. A guest session remains available on the public interface.
