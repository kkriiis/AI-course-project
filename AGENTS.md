## ResearcherOS research state

`koi-research` is a local symlink to the `koi/research` worktree of this repository. That branch stores the research state used by ResearcherOS. Never commit the symlink. Commit and push research state only from the linked worktree and only to `koi/research`.

## Zotero

The user's Zotero web library has user ID `22896170`. Its API key is stored in the Windows user environment variable `ZOTERO_API_KEY`; never print it or commit it to the repository. Access the Zotero Web API at `https://api.zotero.org/users/22896170/` using the `Zotero-API-Key` request header. The sandbox may not expose the user environment or allow network access, so an approved command outside the sandbox may be required. Read access was verified; request write access only if needed and authorized.
