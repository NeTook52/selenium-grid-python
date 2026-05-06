def test_dns_title(driver):
    driver.get("https://www.dns-shop.ru/")
    # Проверяем, что в заголовке есть "DNS"
    assert "DNS" in driver.title
    print(f"\nТест успешно прошел в браузере: {driver.name}")

def test_search_field(driver):
    driver.get("https://www.dns-shop.ru/")
    search_input = driver.find_element("name", "q")
    assert search_input.is_displayed()