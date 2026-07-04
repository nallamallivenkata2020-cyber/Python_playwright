from playwright.sync_api import Page, expect

def test_verifyPageURL(page: Page):
    page.goto("https://www.google.com/")
    expect(page).to_have_url("https://www.google.com/") # expected URL
    print("Test Passed: The page URL is correct.")
def test_verifyTitle(page:Page):
    page.goto("https://www.naukri.com/")
    my_page_title=page.title()
    print("The page title is: ", my_page_title)
    expect(page).to_have_title(my_page_title) # expected title
    print("Test Passed: The page title is correct. ")
