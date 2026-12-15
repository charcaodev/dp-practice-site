# Development and releases

Run these commands from the repository root with Python 3.12 or newer.

## Preview the site

```sh
python3 offline/launcher.py
```

The source launcher uses a locally installed JDK and Zig or Clang if available. Python in the source checkout downloads Pyodide. Use a release archive to practice fully offline.

To preview only the static site, run `python3 -m http.server 8765 --directory site` and open [http://127.0.0.1:8765](http://127.0.0.1:8765).

## Update the site

- `site/` contains the generated pages and practice data.
- `authoring/` contains page templates, topic definitions, problem batches, and their generated intermediate data.
- `offline/` contains the local launcher, native language harnesses, and release tooling.

After editing templates or topic definitions, run `python3 authoring/build.py`. Commit the regenerated pages along with the source changes.

For a problem batch change, run the batch, merge its topic, then rebuild. For example:

```sh
PYTHONPATH=authoring python3 authoring/problems/b26.py
python3 authoring/merge.py dp
python3 authoring/build.py
```

If another topic reuses the changed problem, merge that topic too. For example, run `python3 authoring/merge.py graph` for graphs. The available topic names are in `authoring/merge.py`.

## Update learning cards

Edit the topic file in `authoring/lessons/`. Each blank-line-separated block has a pattern key from the topic’s categories, two diagram labels, and an optional diagram type on the first line. Then give the question, rule, common mistake, and input cells on separate lines. Use underscores for spaces in labels and cells.

Each step has the form `01|3 5 ·|Add 2 to the first value to get 5.` The first field highlights zero-based input positions 0 and 1. Use `-` for none. The second field gives the state cells, with `·` for an empty cell. The last field explains the step. For graphs, positions follow the order in which vertices first occur in the edge list. Trees use level order with placeholders for missing children.

For an optional Python example, add a self-contained section starting with `# lesson topic.KEY` in `authoring/lessons/examples.py`. Include an assertion for the worked example. Run `python3 authoring/lessons/examples.py` to check the examples and `python3 authoring/build.py` to validate coverage and regenerate the pages.

## Build a release

Run the **Offline release** workflow in GitHub Actions. Leave the version blank to produce test artifacts, or supply a version such as `v1.1.0` to publish after the platform checks pass. Pushing a version tag also triggers the workflow.

For a local build, install PyInstaller and run `python3 offline/package.py`. The build needs internet access to download the bundled toolchains. The resulting archive is written to `dist/`.

The project code uses the MIT license. The release includes notices for bundled third-party components. Run Java and C++ solutions you trust, since those programs execute with your OS account's permissions.
