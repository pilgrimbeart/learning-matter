"""Compare the offline viewer with the first confirmation trial."""

from pathlib import Path

import numpy as np
from playwright.sync_api import sync_playwright

data = np.load("results/confirm.npz")
memory, traces = data["memory"][0], data["traces"][0]
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(Path("viewer.html").resolve().as_uri())
    page.evaluate("play(false);seek(48)")
    assert page.evaluate("ring.m[30] > 0")
    page.click("#play")
    page.wait_for_function("ring.t > 48", timeout=7000)
    for arm in range(4):
        page.select_option("#mode", index=1 + arm % 2)
        page.select_option("#order", index=arm // 2)
        page.evaluate("play(false)")
        for k, n in enumerate((0, 8, 32, 64)):
            actual, responses = page.evaluate(
                """n=>{
                seek(n ? events[4*n-1][0]+186 : 0)
                return [Array.from(train.m),[0,24,48,72].map(x=>measure(train.m,x))]
            }""",
                n,
            )
            np.testing.assert_allclose(
                actual, memory[arm, k].flatten(), atol=1e-10, rtol=0
            )
            np.testing.assert_allclose(responses, traces[arm, k], atol=1e-10, rtol=0)
        page.click("#end")
        page.check("#erase")
        np.testing.assert_allclose(
            page.evaluate("Array.from(memory())"),
            memory[arm, 8].flatten(),
            atol=1e-10,
            rtol=0,
        )
        page.click("#pa")
        page.click("#end")
        page.click("#back")
        page.uncheck("#erase")
        page.evaluate("seek(0)")
        assert page.evaluate("train.m.every(v=>v===0)")
    from capacity import events, probe, simulate

    for mode, loss in [(3, 0), (4, 1 / 64), (5, 0)]:
        model = "polarity" if mode == 5 else "original"
        page.select_option("#mode", index=mode)
        m = simulate(events(7000, 0, 12, False, 1), loss=loss, model=model)[0]
        for button in ("#jump", "#end"):
            page.click(button)
            if button == "#end":
                m = simulate(
                    events(7000, 1, 12, False, target=3), m, loss=loss, model=model
                )[0]
            actual, tr = page.evaluate(
                "[Array.from(train.m),[0,24,48,72].map(x=>measure(train.m,x))]"
            )
            np.testing.assert_allclose(actual, m.flatten(), rtol=0, atol=1e-10)
            np.testing.assert_allclose(
                tr, probe(m, loss=loss, model=model), rtol=0, atol=1e-10
            )
            print(mode, button, page.locator("#diff").inner_text())
    page.set_viewport_size({"width": 375, "height": 800})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert not errors, errors
    print("Viewer checks passed")
