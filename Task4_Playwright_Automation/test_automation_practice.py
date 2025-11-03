"""
Task 4: Playwright Automation for Rahul Shetty Academy Practice Page
Automated tests for various elements on the practice page
"""

import pytest
from playwright.sync_api import Page, expect
import time


class TestAutomationPractice:
    """Test suite for Automation Practice page"""

    BASE_URL = "https://rahulshettyacademy.com/AutomationPractice/"

    def test_radio_buttons(self, page: Page):
        """Test radio button selection"""
        page.goto(self.BASE_URL)

        # Select Radio Button 1
        radio1 = page.locator("input[value='radio1']")
        radio1.check()
        expect(radio1).to_be_checked()
        print("✓ Radio button 1 selected successfully")

        # Select Radio Button 2
        radio2 = page.locator("input[value='radio2']")
        radio2.check()
        expect(radio2).to_be_checked()
        expect(radio1).not_to_be_checked()  # Radio1 should be unchecked
        print("✓ Radio button 2 selected successfully")

        # Select Radio Button 3
        radio3 = page.locator("input[value='radio3']")
        radio3.check()
        expect(radio3).to_be_checked()
        print("✓ Radio button 3 selected successfully")

    def test_suggestion_class_example(self, page: Page):
        """Test autocomplete/suggestion functionality"""
        page.goto(self.BASE_URL)

        # Type in the suggestion input
        suggestion_input = page.locator("#autocomplete")
        suggestion_input.fill("Ind")
        page.wait_for_timeout(1000)  # Wait for suggestions to appear

        # Select India from suggestions
        page.locator("div.ui-menu-item div:has-text('India')").click()

        # Verify the selected value
        expect(suggestion_input).to_have_value("India")
        print("✓ Autocomplete suggestion selected successfully")

    def test_dropdown_example(self, page: Page):
        """Test dropdown selection"""
        page.goto(self.BASE_URL)

        # Select from dropdown
        dropdown = page.locator("#dropdown-class-example")
        dropdown.select_option("option2")

        # Verify selection
        expect(dropdown).to_have_value("option2")
        print("✓ Dropdown option selected successfully")

        # Select another option
        dropdown.select_option("option3")
        expect(dropdown).to_have_value("option3")
        print("✓ Another dropdown option selected successfully")

    def test_checkboxes(self, page: Page):
        """Test checkbox selection"""
        page.goto(self.BASE_URL)

        # Check Option1
        checkbox1 = page.locator("#checkBoxOption1")
        checkbox1.check()
        expect(checkbox1).to_be_checked()
        print("✓ Checkbox 1 checked successfully")

        # Check Option2
        checkbox2 = page.locator("#checkBoxOption2")
        checkbox2.check()
        expect(checkbox2).to_be_checked()
        print("✓ Checkbox 2 checked successfully")

        # Check Option3
        checkbox3 = page.locator("#checkBoxOption3")
        checkbox3.check()
        expect(checkbox3).to_be_checked()
        print("✓ Checkbox 3 checked successfully")

        # Uncheck Option1
        checkbox1.uncheck()
        expect(checkbox1).not_to_be_checked()
        print("✓ Checkbox 1 unchecked successfully")

    def test_switch_window(self, page: Page):
        """Test opening new window/tab"""
        page.goto(self.BASE_URL)

        # Click on "Open Window" button
        with page.expect_popup() as popup_info:
            page.locator("#openwindow").click()

        new_page = popup_info.value
        new_page.wait_for_load_state()

        # Verify new window opened
        expect(new_page).to_have_url("https://www.qaclickacademy.com/")
        print(f"✓ New window opened: {new_page.url}")

        new_page.close()

    def test_switch_tab(self, page: Page):
        """Test opening new tab"""
        page.goto(self.BASE_URL)

        # Click on "Open Tab" button
        with page.expect_popup() as popup_info:
            page.locator("#opentab").click()

        new_tab = popup_info.value
        new_tab.wait_for_load_state()

        # Verify new tab opened
        print(f"✓ New tab opened: {new_tab.url}")
        new_tab.close()

    def test_alert_handling(self, page: Page):
        """Test alert box handling"""
        page.goto(self.BASE_URL)

        # Test with name input
        name_input = page.locator("#name")
        name_input.fill("Test User")

        # Handle alert dialog
        page.on("dialog", lambda dialog: dialog.accept())

        # Click Alert button
        page.locator("#alertbtn").click()
        page.wait_for_timeout(500)

        print("✓ Alert handled successfully")

    def test_confirm_alert(self, page: Page):
        """Test confirm alert handling"""
        page.goto(self.BASE_URL)

        # Test with name input
        name_input = page.locator("#name")
        name_input.fill("Confirm Test")

        # Handle confirm dialog - Accept
        page.on("dialog", lambda dialog: dialog.accept())

        # Click Confirm button
        page.locator("#confirmbtn").click()
        page.wait_for_timeout(500)

        print("✓ Confirm alert accepted successfully")

    def test_show_hide_elements(self, page: Page):
        """Test show/hide element functionality"""
        page.goto(self.BASE_URL)

        textbox = page.locator("#displayed-text")

        # Initially visible
        expect(textbox).to_be_visible()
        print("✓ Element is initially visible")

        # Click Hide button
        page.locator("#hide-textbox").click()
        expect(textbox).to_be_hidden()
        print("✓ Element hidden successfully")

        # Click Show button
        page.locator("#show-textbox").click()
        expect(textbox).to_be_visible()
        print("✓ Element shown successfully")

    def test_web_table(self, page: Page):
        """Test web table interaction"""
        page.goto(self.BASE_URL)

        # Get table element
        table = page.locator("table[name='courses']")
        expect(table).to_be_visible()

        # Get all rows
        rows = table.locator("tbody tr")
        row_count = rows.count()
        print(f"✓ Table has {row_count} rows")

        # Get data from first row
        first_row = rows.nth(0)
        columns = first_row.locator("td")
        column_count = columns.count()
        print(f"✓ First row has {column_count} columns")

        # Print first row data
        for i in range(column_count):
            cell_text = columns.nth(i).text_content()
            print(f"  Column {i+1}: {cell_text}")

    def test_hover_example(self, page: Page):
        """Test mouse hover functionality"""
        page.goto(self.BASE_URL)

        # Hover over the "Mouse Hover" button
        hover_button = page.locator("#mousehover")
        hover_button.scroll_into_view_if_needed()
        hover_button.hover()

        # Wait for hover content to appear
        page.wait_for_timeout(500)

        # Click on "Top" link
        top_link = page.locator("a[href='#top']")
        expect(top_link).to_be_visible()
        top_link.click()

        print("✓ Mouse hover and click performed successfully")

    def test_iframe_handling(self, page: Page):
        """Test iframe interaction"""
        page.goto(self.BASE_URL)

        # Scroll to iframe
        iframe_element = page.locator("#courses-iframe")
        iframe_element.scroll_into_view_if_needed()

        # Get iframe
        iframe = page.frame_locator("#courses-iframe")

        # Interact with content inside iframe
        # Note: The actual iframe content may vary
        expect(iframe_element).to_be_visible()
        print("✓ iFrame located and visible")

    def test_full_workflow(self, page: Page):
        """Test complete workflow combining multiple elements"""
        page.goto(self.BASE_URL)

        print("\n=== Starting Full Workflow Test ===")

        # 1. Select radio button
        page.locator("input[value='radio2']").check()
        print("1. Radio button selected")

        # 2. Select from dropdown
        page.locator("#dropdown-class-example").select_option("option2")
        print("2. Dropdown option selected")

        # 3. Check checkboxes
        page.locator("#checkBoxOption1").check()
        page.locator("#checkBoxOption2").check()
        print("3. Checkboxes selected")

        # 4. Fill autocomplete
        suggestion_input = page.locator("#autocomplete")
        suggestion_input.fill("Uni")
        page.wait_for_timeout(1000)
        page.locator("div.ui-menu-item div:has-text('United States (USA)')").click()
        print("4. Autocomplete filled")

        # 5. Hide/Show element
        page.locator("#hide-textbox").click()
        page.wait_for_timeout(500)
        page.locator("#show-textbox").click()
        print("5. Hide/Show completed")

        print("=== Full Workflow Test Completed Successfully ===\n")


# Pytest configuration
@pytest.fixture(scope="function")
def page(browser):
    """Create a new page for each test"""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="session")
def browser():
    """Create browser instance for the session"""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Set to True for headless mode
        yield browser
        browser.close()


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
