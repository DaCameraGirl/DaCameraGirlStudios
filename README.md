# DaCameraGirl Studios

The website at [dacameragirlstudios.com](https://dacameragirlstudios.com): the studio homepage, the founder page, project case studies, and the privacy and terms pages.

This repository holds only the public website: plain HTML, CSS and images, with no trackers, web fonts or third-party requests.

## Editing

1. Change `tools/projects.json` (founder, categories and project text; a new approved release is one entry there), `tools/build.py` (page structure) or `assets/`.
2. Run `python tools/build.py` to regenerate the pages, then `python tools/check.py`.
3. Commit the generated pages with the change. CI runs the same check.

To add the founder portrait after approval: `python tools/portrait.py PHOTO.jpg` (crops to 4:5, strips metadata, updates the content file), then build and check.

Only projects approved for publication may be linked. `tools/approved-hosts.txt` lists them, and the hosting platform checks every link again on the exact commit before it deploys.

## License

Copyright 2026 Angela Hudson Nelson (DaCameraGirl Studios). All rights reserved. The project names, screenshots and text are not licensed for reuse.
