# Maintaining a release

Keep the source, documentation and versioned download consistent.

1. Review the working tree and preserve unrelated changes.
2. Update VERSION, CHANGELOG and the release notes for the actual change.
3. Run static checks, unit tests and the Blender checks relevant to any changed behavior.
4. Check documentation links, example provenance, privacy and the scope of media permissions.
5. Inspect the final diff and create a focused commit on the intended branch.
6. Publish with a normal push. Do not rewrite existing public tags or force-push shared history.
7. Create a versioned ZIP from the committed source and publish its SHA-256 checksum.
8. Verify the public repository, release tag, downloadable archive and installation layout.

Do not include local chat histories, operator configuration, private reports, credentials, generator weights or unrelated model files. Demo images have separate provenance; do not present them as an MIT asset pack.

The optional maintainer bridge stages selected text/Python changes through prepare → validate → apply. Apply may automatically publish under that installation's operator policy. Binary media and GitHub templates are handled as an ordinary reviewed repository change; never bypass the bridge allowlist.

A user hold on modeling or publication takes precedence over automated maintenance. New documentation alone does not validate a previously untested model or target platform.
