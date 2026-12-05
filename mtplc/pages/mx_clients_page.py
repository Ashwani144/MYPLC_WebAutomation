"""Mexico-specific client application page object."""

from __future__ import annotations

import logging
import re

from playwright.sync_api import expect

from mtplc.pages.clients_page import ClientsPage


LOGGER = logging.getLogger(__name__)


class MXClientsPage(ClientsPage):
    """Start a new application with International → Mexico selected."""

    INTERNATIONAL = "xpath=//h3[normalize-space()='International']"
    MEXICO_CHECKBOX = (
        "xpath=//label[normalize-space()='Mexico']"
        "//input[@type='checkbox']"
    )

    def select_mexico(self) -> None:
        """Expand International if needed and select Mexico."""
        checkbox = self.page.locator(self.MEXICO_CHECKBOX)

        # International may already be expanded.
        if not checkbox.is_visible():
            international = self.page.locator(self.INTERNATIONAL)
            expect(international).to_be_visible(timeout=15000)
            international.click(timeout=15000)

        expect(checkbox).to_be_visible(timeout=15000)
        expect(checkbox).to_be_enabled(timeout=15000)

        if not checkbox.is_checked():
            checkbox.check(timeout=15000)

        expect(checkbox).to_be_checked(timeout=15000)
        LOGGER.info("Mexico certification selected")

    def start_new_mx_file_application(self) -> str:
        """Start a Mexico application and return its numeric ID."""
        self.click_new_file_application()
        self.select_mexico()
        self.click_start_application()

        expect(self.page).to_have_url(
            re.compile(r".*/admin/applications#/details/(\d+)/details/?"),
            timeout=60000,
        )

        match = re.search(
            r"#/details/(\d+)/details/?",
            self.page.url,
        )
        if match is None:
            raise AssertionError(
                "The Mexico application Details page did not open. "
                f"Current URL: {self.page.url}"
            )

        application_id = match.group(1)
        LOGGER.info(
            "New Mexico File Application %s started successfully",
            application_id,
        )
        return application_id