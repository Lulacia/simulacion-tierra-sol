from playwright.sync_api import sync_playwright, expect
import time

def verify_moon_simulation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the simulation
        page.goto("http://localhost:8000")

        # Wait for the canvas to appear (meaning Three.js initialized)
        page.wait_for_selector("canvas")

        # Wait a bit for the animation to run
        time.sleep(2)

        # Check if 'moon' variable is defined in the window context
        # Since we used `let moon` in the module script, it's not directly on window.
        # But wait, the script is type="module". Top level variables are not global.
        # However, the code structure is inside a module.
        # I can't easily access the variables from outside unless I attach them to window.
        # But I can visually check it.

        # Taking a screenshot
        page.screenshot(path="verification/moon_simulation.png")
        print("Screenshot taken.")

        browser.close()

if __name__ == "__main__":
    verify_moon_simulation()
