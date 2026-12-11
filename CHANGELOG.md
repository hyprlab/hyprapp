# Changelog

All notable changes to Hyprapp are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## Unreleased

### Added
- Reloading the page brings back the dialog that was open, as it was: the
  settings section and its scroll position, a record being written or edited,
  the search and its results, an open record. Arriving at the page any other
  way starts with nothing open
- Cloudflare Turnstile is set up in Settings > Security. The keys are saved
  only after a challenge rendered with them passes, so a wrong key can't lock
  anyone out of sign-in, and `flask turnstile off` turns it off from the
  server. The TURNSTILE_* variables still work as a fresh-install default
- Report an issue, in Settings > About, opens the app's issues page on GitHub
- Admins can check GitHub for a newer release in Settings > About. The app
  never checks by itself

### Changed
- Settings > About is a single plain column: the version, the license, links
  to hyprlab.co and the source, and a link to the release notes on GitHub in
  place of the changelog and the list of technologies
- New and edited records are written in a full-height panel that slides in
  from the right, with the list still in view beside it
- The light and dark switch is in the sidebar's footer, beside Settings,
  instead of the top bar
- The account at the foot of the sidebar is a rounded card, with a larger,
  square avatar and the name over the email
- The chosen row in the sidebar and in Settings is a rounded grey pill with
  a short accent bar halfway between it and the window's edge, instead of a
  bar along its edge
- The light theme's accent is slate instead of yellow, for contrast: buttons,
  checkboxes, chosen options, markers, focus outlines and the logo. The dark
  theme keeps the yellow
- Backgrounds, borders and text are neutral greys in both themes, without
  the yellow tint of the light theme or the blue of the dark
- The dark theme is lighter: charcoal backgrounds instead of near-black, with
  brighter borders and secondary text, so it is easier to read
- In the dark theme, messages such as Deleted with Undo are a dark pill with
  light text, and errors a dark red one, instead of a light pill the yellow
  Undo was hard to read on
- In the light theme, the chosen row in the sidebar, settings and search is a
  darker grey instead of yellow, marked by a bar in the accent
- The chosen option of a segmented control, such as the default view, is shown
  in the accent color
- Secondary text and the red of errors have more contrast, meeting WCAG AA
  in both themes; the fields for adding a user and the search box have
  labels a screen reader can read
- `tools/release-notes.sh` names the sections New features, Changes, Fixes
  and Translations and ends with a Full changelog link, without the list of
  commits; docs/RELEASING.md shows the short form the notes take
- Changing a password signs the account out everywhere else, remember-me
  cookies included
- Settings opens as a two-pane window: the sections are listed in a rail on
  the left, with About pinned at its foot, and the chosen section fills the
  right. On a phone it opens as a list, and each section has a Back button

### Fixed
- Undo on the toast after deleting a record from its open view stays on
  screen; with animations on it used to vanish along with the view
- The Claude Code guard hook refuses a push whose commits carry AI
  attribution however long the history is; before, `grep -q` ended the pipe
  early and, under `pipefail`, the check passed
- The guard hook judges staging CLAUDE.md or `.claude/` by the repository
  the `git add` targets (after a `cd`, or with `git -C`), not by the project
  the session was opened in, so working on the template from an app's session
  is no longer refused, and an app's files are refused from anywhere
- `db.session.begin_nested()` rolls back under SQLite; the sqlite3 driver
  committed a released savepoint
- `tools/release-notes.sh` builds the compare link when the origin remote uses
  an SSH host alias (`git@github-hyprlab:...`) or an `ssh://` URL; it printed
  a broken link before
- The pre-commit hook allows committing the removal of CLAUDE.md from the
  index, which it refused along with adding it

## [1.0.0] — 2026-09-24

### Added
- The application shell from Hyprfeed: a sidebar with pinned head and foot, a
  sticky topbar with search, sort and view controls, a tabbed settings modal,
  a detail sheet that slides in from below, a Ctrl/Cmd+K search palette,
  toasts with Undo, pull to refresh, and light and dark themes
- Email sign-in and sign-up with optional Cloudflare Turnstile, a throttle on
  failed sign-ins, and a first-run setup wizard that creates the admin account
- An admin panel for users, registration and instance settings, changeable
  while the app runs
- A worked example model, Item, wired through the list and card views, paging
  with optional infinite scroll, the detail sheet, search and the JSON API
- A Docker image running gunicorn with SQLite in one volume, a health check
  at `/healthz`, and `flask` commands to create users, reset passwords and
  back up the database
- The release machinery: SemVer, this changelog rendered in the About tab,
  Conventional Commits enforced by a git hook, a documentation checker, and
  the beta and stable procedures in docs/RELEASING.md
