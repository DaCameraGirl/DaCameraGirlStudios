# DaCameraGirl Software Studios

The website at [dacameragirlstudios.com](https://dacameragirlstudios.com): the studio's homepage and its project showcases.

This repository holds only the public website: plain HTML, CSS and images, with no trackers, web fonts or third-party requests.

## Editing

1. Change `tools/projects.json` (project text), `tools/build.py` (page structure) or `assets/`.
2. Run `python tools/build.py` to regenerate the pages, then `python tools/check.py`.
3. Commit the generated pages with the change. CI runs the same check.

Only projects approved for publication may be linked. `tools/approved-hosts.txt` lists them, and the hosting platform checks every link again on the exact commit before it deploys.

## License

Copyright 2026 DaCameraGirl Software Studios. All rights reserved. The project names, screenshots and text are not licensed for reuse.
