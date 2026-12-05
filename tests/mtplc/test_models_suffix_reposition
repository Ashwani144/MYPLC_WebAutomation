"""Create model and Additional Company data in one application."""

from __future__ import annotations

import secrets

import pytest
from playwright.sync_api import expect

from mtplc.config.settings import settings
from mtplc.pages.application_details_page import ApplicationDetailsPage
from mtplc.pages.applications_page import ApplicationsPage
from mtplc.pages.clients_page import ClientsPage
from mtplc.pages.launch_page import LaunchPage
from mtplc.pages.login_page import LoginPage
from mtplc.pages.models_suffix_reposition_page import (
    ModelsSuffixRepositionPage,
)


SCENARIO_NAME = "Create Models and Additional Company Sections with Suffixes"
SCENARIO_STEPS = [
    "Vanessa: log in successfully",
    "Vanessa: create a new cUPC application and complete initial setup",
    "Vanessa: navigate to Models and All Models",
    "Vanessa: add three main model sections with their model and suffix data",
    "Vanessa: open the Additional Companies tab",
    "Vanessa: create an Additional Company and its first section",
    "Vanessa: add three Addco model rows linked to the main model numbers",
    "Vanessa: add a suffix with three suffix data rows to the first section",
    "Vanessa: add a second Addco section after the first section",
    "Vanessa: add two Addco model rows linked to the main model numbers",
    "Vanessa: add a suffix with two suffix data rows to the second section",
]


def _start_step(request: pytest.FixtureRequest, number: int) -> None:
    request.node.user_properties.append(("workflow_step_started", number))


def _complete_step(request: pytest.FixtureRequest, number: int) -> None:
    request.node.user_properties.append(("workflow_step_completed", number))


def _add_main_models(
    models_page: ModelsSuffixRepositionPage,
    brand: str,
    numbers: list[str],
    descriptions: list[str],
) -> None:
    models_page.save_first_model(
        model_number=numbers[0],
        description=descriptions[0],
        new_section=True,
    )
    for index in range(1, len(numbers)):
        models_page.add_model_row_after(
            section_brand_name=brand,
            after_model_number=numbers[index - 1],
            model_number=numbers[index],
            description=descriptions[index],
        )


def _add_main_suffix(
    models_page: ModelsSuffixRepositionPage,
    brand: str,
    suffix_name: str,
    suffix_description: str,
    keys: list[str],
    values: list[str],
) -> None:
    models_page.add_suffix(
        section_brand_name=brand,
        suffix_name=suffix_name,
        suffix_description=suffix_description,
        suffix_key=keys[0],
        suffix_value=values[0],
    )
    for index in range(1, len(keys)):
        models_page.add_suffix_row_after(
            section_brand_name=brand,
            after_suffix_key=keys[index - 1],
            suffix_key=keys[index],
            suffix_value=values[index],
        )


@pytest.mark.regression
def test_create_models_and_addco_sections_with_suffix_data(
    page,
    request: pytest.FixtureRequest,
) -> None:
    """Create three main sections, then two linked Addco sections."""
    request.node.user_properties.append(
        ("workflow_scenario_name", SCENARIO_NAME)
    )
    request.node.user_properties.append(
        ("workflow_scenario_steps", SCENARIO_STEPS)
    )

    launch_page = LaunchPage(page)
    login_page = LoginPage(page)
    clients_page = ClientsPage(page)

    # Login and create the application.
    _start_step(request, 1)
    launch_page.open()
    login_page.validate_login_page()
    username, password = settings.credentials_for("vanessa")
    login_page.login(username=username, password=password)
    login_page.wait_for_login_navigation()
    login_page.validate_successful_login()
    _complete_step(request, 1)

    _start_step(request, 2)
    clients_page.open_client_applications(ClientsPage.CLIENT_ID)
    application_id = clients_page.start_new_file_application()
    request.node.user_properties.append(
        ("application_number", f"P-{application_id}")
    )
    details_page = ApplicationDetailsPage(page)
    details_page.validate_application_details(application_id)
    details_page.complete_initial_application_setup()
    details_page.click_models_tab()
    ApplicationsPage(page).click_all_models()
    _complete_step(request, 2)
    _complete_step(request, 3)

    models_page = ModelsSuffixRepositionPage(page)
    token = secrets.token_hex(3).upper()

    # Main Models: first section, three models, three suffix values.
    brand_one = f"Reposition Brand One {token}"
    model_numbers = [
        f"REPOSITION_MODEL_{index:03d}_{token}"
        for index in range(1, 9)
    ]
    descriptions = [f"Main model description {index} {token}" for index in range(1, 9)]
    first_models = model_numbers[0:3]
    first_suffix_keys = [f"MAIN_SUFFIX_{index}_{token}" for index in range(1, 4)]
    first_suffix_values = [f"Main suffix value {index} {token}" for index in range(1, 4)]

    _start_step(request, 4)
    models_page.add_first_section(
        brand_name=brand_one,
        header=f"Main Header One {token}",
        footer=f"Main Footer One {token}",
    )
    _add_main_models(
        models_page, brand_one, first_models, descriptions[0:3]
    )
    _add_main_suffix(
        models_page,
        brand_one,
        f"Main suffix one {token}",
        f"Main suffix description one {token}",
        first_suffix_keys,
        first_suffix_values,
    )

    # Main Models: second section, three models, three suffix values.
    brand_two = f"Reposition Brand Two {token}"
    second_models = model_numbers[3:6]
    second_suffix_keys = [f"MAIN_SUFFIX_{index}_{token}" for index in range(4, 7)]
    second_suffix_values = [f"Main suffix value {index} {token}" for index in range(4, 7)]
    models_page.add_section_after(
        anchor_brand_name=brand_one,
        brand_name=brand_two,
        header=f"Main Header Two {token}",
        footer=f"Main Footer Two {token}",
    )
    _add_main_models(
        models_page, brand_two, second_models, descriptions[3:6]
    )
    _add_main_suffix(
        models_page,
        brand_two,
        f"Main suffix two {token}",
        f"Main suffix description two {token}",
        second_suffix_keys,
        second_suffix_values,
    )

    # Main Models: third section, two models and two suffix values.
    brand_three = f"Reposition Brand Three {token}"
    third_models = model_numbers[6:8]
    third_suffix_keys = [f"MAIN_SUFFIX_{index}_{token}" for index in range(7, 9)]
    third_suffix_values = [f"Main suffix value {index} {token}" for index in range(7, 9)]
    models_page.add_section_after(
        anchor_brand_name=brand_two,
        brand_name=brand_three,
        header=f"Main Header Three {token}",
        footer=f"Main Footer Three {token}",
    )
    _add_main_models(
        models_page, brand_three, third_models, descriptions[6:8]
    )
    _add_main_suffix(
        models_page,
        brand_three,
        f"Main suffix three {token}",
        f"Main suffix description three {token}",
        third_suffix_keys,
        third_suffix_values,
    )
    _complete_step(request, 4)

    # Additional Companies: create an Addco and its first section.
    _start_step(request, 5)
    additional_companies = page.locator(
        "xpath=//a[normalize-space()='Additional Companies']"
    ).last
    expect(additional_companies).to_be_visible(timeout=30000)
    additional_companies.click(timeout=15000)
    _complete_step(request, 5)

    addco_name = f"Automation Addco {token}"
    addco_brand_one = f"Addco Brand One {token}"
    addco_model_numbers = [f"ADDCO_MODEL_{i:03d}_{token}" for i in range(1, 6)]

    addco_first_rows = [
        (model_numbers[i], addco_model_numbers[i], f"Addco description {i + 1} {token}")
        for i in range(3)
    ]
    addco_suffix_rows_one = [
        (f"ADDCO_SUFFIX_{i}_{token}", f"Addco suffix value {i} {token}")
        for i in range(1, 4)
    ]

    _start_step(request, 6)
    models_page.addco_first_company_section(
        company_name=addco_name,
        brand_name=addco_brand_one,
        header=f"Addco Header One {token}",
        footer=f"Addco Footer One {token}",
        rows=addco_first_rows,
    )
    _complete_step(request, 6)
    _complete_step(request, 7)

    _start_step(request, 8)
    models_page.addco_suffix(
        brand_name=addco_brand_one,
        suffix_name=f"Addco suffix one {token}",
        suffix_description=f"Addco suffix description one {token}",
        rows=addco_suffix_rows_one,
    )
    _complete_step(request, 8)

    # Add the second Addco section, with two rows linked to main models.
    addco_brand_two = f"Addco Brand Two {token}"
    addco_second_rows = [
        (model_numbers[i + 3], addco_model_numbers[i + 3], f"Addco description {i + 4} {token}")
        for i in range(2)
    ]
    addco_suffix_rows_two = [
        (f"ADDCO_SUFFIX_{i}_{token}", f"Addco suffix value {i} {token}")
        for i in range(4, 6)
    ]

    _start_step(request, 9)
    models_page.addco_section_after(
        anchor_brand=addco_brand_one,
        company_name=addco_name,
        brand_name=addco_brand_two,
        header=f"Addco Header Two {token}",
        footer=f"Addco Footer Two {token}",
        rows=addco_second_rows,
    )
    _complete_step(request, 9)
    _complete_step(request, 10)

    _start_step(request, 11)
    models_page.addco_suffix(
        brand_name=addco_brand_two,
        suffix_name=f"Addco suffix two {token}",
        suffix_description=f"Addco suffix description two {token}",
        rows=addco_suffix_rows_two,
    )
    _complete_step(request, 11)

    request.node.user_properties.append(
        ("main_model_numbers", ", ".join(model_numbers))
    )
    request.node.user_properties.append(
        ("addco_name", addco_name)
    )
    request.node.user_properties.append(
        ("addco_model_numbers", ", ".join(addco_model_numbers))
    )
