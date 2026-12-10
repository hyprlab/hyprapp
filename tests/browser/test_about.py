"""The About section: the app, its links, and Check for updates."""

import json

import pytest
from playwright.sync_api import expect


def about(page):
    page.get_by_role("button", name="Settings").click()
    page.locator('.settings-navitem[data-section="about"]').click()
    pane = page.locator('.settings-pane[data-pane="about"]')
    expect(pane).to_be_visible()
    return pane


def test_the_about_section(page):
    from hyprapp import __version__

    pane = about(page)
    expect(pane.locator(".about-name")).to_have_text("Hyprapp")
    expect(pane.locator(".about-version")).to_have_text(f"Version {__version__}")
    repo = "https://github.com/hyprlab/hyprapp"
    for name, href in {
        "GNU AGPL-3.0": "https://www.gnu.org/licenses/agpl-3.0.html",
        "Hyprlab": "https://hyprlab.co",
        f"What's new in {__version__}": f"{repo}/releases",
        "Source code": repo,
        "Report an issue": f"{repo}/issues",
    }.items():
        link = pane.get_by_role("link", name=name, exact=True)
        expect(link).to_have_attribute("href", href)
        expect(link).to_have_attribute("target", "_blank")


@pytest.mark.parametrize(
    "status, body, says, how",
    [
        (200, {"newer": None}, "Hyprapp is up to date.", False),
        (200, {"newer": "9.0.0"}, "Hyprapp 9.0.0 is available.", True),
        (400, {"error": "Couldn't get the list."}, "Couldn't get the list.", False),
    ],
)
def test_checking_for_updates(page, status, body, says, how):
    page.route(
        "**/admin/updates",
        lambda route: route.fulfill(status=status, content_type="application/json", body=json.dumps(body)),
    )
    pane = about(page)
    button = pane.get_by_role("button", name="Check for updates")
    expect(pane.locator("#update-status")).to_be_empty()
    before = button.bounding_box()
    button.click()
    expect(pane.locator("#update-status")).to_have_text(says)
    expect(pane.locator("#update-how")).to_be_visible(visible=how)
    expect(button).to_be_enabled()
    assert button.bounding_box() == before


def test_only_admins_check_for_updates(new_page, api, server):
    from .conftest import Api

    api.post("/admin/users", {"username": "bob@example.com", "password": "password1"})
    page = new_page(Api(server).login("bob@example.com", "password1"))
    page.goto("/")
    pane = about(page)
    expect(pane.get_by_role("link", name="What's new in")).to_be_visible()
    expect(pane.locator("#update-check")).to_have_count(0)
