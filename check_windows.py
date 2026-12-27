"""Numerical regression and local browser checks after the window studies."""

from pathlib import Path

import numpy as np
from playwright.sync_api import sync_playwright

from experiment import simulate
from local_erasure import trial


def numerical():
    for model in ("adaptive", "spread", "absolute"):
        saved = np.load(f"results/erase_{model}_test_12_6_0_192.npz")
        for key, value in zip(
            ("states", "patch", "r", "direction", "scores"),
            trial(saved["seeds"][0], model, 12, 6, False, 192),
        ):
            np.testing.assert_allclose(value, saved[key][0], atol=1e-12, rtol=0)
        # A zero-width memory accepts an identical arrival. Check the first
        # transmitted slow tick before reflection or other inputs can reach it.
        state = np.zeros((96, 3 if model == "adaptive" else 4))
        state[0, :3] = [0.8, 0, 1]
        _, obs, _ = simulate([(0, 0, 1)], state, model=model, observe=[1])
        np.testing.assert_allclose(obs[3, 0, 0], 0.96 + 0.04 * 0.8)
        state[0, 2] = 0.5
        _, obs, _ = simulate([(0, 0, 1)], state, model=model, observe=[1])
        np.testing.assert_allclose(obs[3, 0, 0], 0.96)


def browser():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        p = b.new_page(viewport={"width": 375, "height": 800})
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.goto(Path("results/windows.html").resolve().as_uri())
        for i in range(8):
            p.select_option("#setting", index=i)
            assert p.locator("#values td").count() == 18
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
            if i == 1:
                assert "0.442" in p.inner_text("#bars")
                assert "10/10 passed" in p.inner_text("#checks")
        assert not errors, errors


if __name__ == "__main__":
    numerical()
    browser()
    print("Window checks passed")
