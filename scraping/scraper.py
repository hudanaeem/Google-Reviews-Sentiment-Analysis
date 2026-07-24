from playwright.sync_api import sync_playwright
import pandas as pd

restaurant = "McDonald's Lahore"

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        slow_mo=500
    )

    page = browser.new_page()

    page.goto("https://www.google.com/maps")

    page.wait_for_timeout(5000)

    # Wait for Google Maps to load
    page.wait_for_timeout(3000)

    # Search box
    search_box = page.get_by_role(
        "combobox",
        name="Search Google Maps"
    )

    search_box.click()

    search_box.fill(restaurant)

    page.keyboard.press("Enter")

    # Wait for results
    page.wait_for_timeout(5000)

    # Click first restaurant
    page.get_by_role(
        "link",
        name="McDonald's - Johar Town",
        exact=True
    ).click()

    page.wait_for_timeout(5000)

    print(page.title())

    # Open Reviews tab
    page.get_by_role(
        "tab",
        name="Reviews for McDonald's -"
    ).click()

    page.wait_for_timeout(5000)

    # Extract reviews
    reviews = page.locator("span.wiI7pd")

    print("Reviews Found:", reviews.count())

    data = []

    for i in range(reviews.count()):

        review = reviews.nth(i).inner_text()

        print(review)

        data.append(review)

    # Save CSV
    df = pd.DataFrame({
        "Review": data
    })

    df.to_csv(
        "data/reviews.csv",
        index=False
    )

    print("CSV Saved Successfully!")

    page.wait_for_timeout(10000)

    browser.close()