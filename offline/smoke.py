"""Exercise all four judges from the bundled UI with external requests blocked."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from playwright.sync_api import expect, sync_playwright

SOLUTIONS = {
    "py": "class Solution:\n    def sumRange(self, nums, queries):\n"
          "        return [sum(nums[a:b+1]) for a,b in queries]\n",
    "js": "function sumRange(nums, queries) {\n"
          "  return queries.map(([a,b]) => nums.slice(a,b+1).reduce((x,y) => x+y, 0));\n}\n",
    "java": """
class Solution {
    public int[] sumRange(int[] nums, int[][] queries) {
        int[] result = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            for (int k = queries[i][0]; k <= queries[i][1]; k++) result[i] += nums[k];
        }
        return result;
    }
}
""",
    "cpp": """
class Solution {
public:
    vector<int> sumRange(vector<int>& nums, vector<vector<int>>& queries) {
        vector<int> result;
        for (auto& q : queries) result.push_back(accumulate(nums.begin()+q[0], nums.begin()+q[1]+1, 0));
        return result;
    }
};
""",
}


def test(origin, chrome):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=chrome)
        context = browser.new_context(service_workers="block")
        external = []

        def offline(route):
            if route.request.url.startswith(origin + "/"):
                route.continue_()
            else:
                external.append(route.request.url)
                route.abort()

        context.route("**/*", offline)
        page = context.new_page()
        browser_errors = []
        page.on("pageerror", lambda error: browser_errors.append(str(error)))
        page.goto(origin + "/prefix-learn.html")
        expect(page.locator("#v1")).to_be_visible()
        page.locator('#syllabus a[href="#lesson-RANGE"]').click()
        page.locator("#step").click()
        expect(page.locator("#scrub")).to_have_value("1")
        page.locator('#exercises .solve[href="prefix.html#p-303"]').click()
        expect(page.locator("#ed")).to_have_value(re.compile("def sumRange"))
        for language, solution in SOLUTIONS.items():
            page.locator("#lang").select_option(language)
            assert "sumRange" in page.locator("#ed").input_value()
            page.locator("#ed").fill(solution)
            page.get_by_role("button", name="Custom input").click()
            page.get_by_label("nums", exact=True).fill("[3,-1,8]")
            page.get_by_label("queries", exact=True).fill("[[1,2],[0,0]]")
            expected = page.get_by_label("Expected output (optional)")
            expected.fill("")
            page.get_by_role("button", name="Run custom").click()
            expect(page.locator(".verdict")).to_have_text("Custom result", timeout=210_000)
            expect(page.locator("#results .case pre").first).to_have_text("[7,3]")
            expected.fill("[7,3]")
            expected.press("Control+Enter")
            expect(page.locator(".verdict")).to_have_text("Custom test passed", timeout=210_000)
            page.get_by_role("button", name="Run examples").click()
            expect(page.get_by_role("button", name="Run examples")).to_be_enabled(timeout=210_000)
            result = page.locator(".verdict").inner_text()
            assert re.fullmatch(r"(\d+) / \1 examples passed", result), page.locator("#out").inner_text()
            page.get_by_role("button", name="Submit", exact=True).click()
            expect(page.get_by_role("button", name="Submit", exact=True)).to_be_enabled(timeout=210_000)
            assert page.locator(".verdict").inner_text() == "Accepted", page.locator("#out").inner_text()
            print(f"{language}: custom input, examples and submission passed", flush=True)
        page.locator("#lang").select_option("cpp")
        page.locator("#ed").fill("this code should fail to compile")
        page.get_by_role("button", name="Run examples").click()
        expect(page.locator(".verdict")).to_have_text("Error", timeout=210_000)
        assert "Solution.cpp" in page.locator(".case").inner_text()
        assert not external, external
        assert not browser_errors, browser_errors


def run_bundle(bundle, chrome):
    launcher = bundle.resolve() / ("Patterns.exe" if os.name == "nt" else "Patterns")
    with tempfile.TemporaryFile() as errors:
        with subprocess.Popen([str(launcher), "--no-browser", "--port", "0"], stdout=subprocess.PIPE,
                              stderr=errors, text=True) as process:
            try:
                line = process.stdout.readline()
                origin = re.search(r"http://127\.0\.0\.1:\d+", line)
                if not origin:
                    raise RuntimeError("The packaged launcher did not start")
                test(origin.group(), chrome)
            except Exception:
                errors.seek(0)
                print(errors.read().decode(errors="replace"), file=sys.stderr)
                raise
            finally:
                process.terminate()
                process.wait(timeout=10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--chrome")
    args = parser.parse_args()
    if args.bundle.is_dir():
        run_bundle(args.bundle, args.chrome)
        return
    with tempfile.TemporaryDirectory(prefix="patterns-smoke-") as directory:
        root = Path(directory)
        if args.bundle.suffix == ".zip":
            shutil.unpack_archive(args.bundle, root)
        else:
            shutil.unpack_archive(args.bundle, root, filter="data")
        run_bundle(next(root.iterdir()), args.chrome)


if __name__ == "__main__":
    main()
