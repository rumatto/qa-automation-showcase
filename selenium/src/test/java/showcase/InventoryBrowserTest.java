package showcase;

import org.junit.jupiter.api.Test;
import org.openqa.selenium.By;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.remote.RemoteWebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.net.MalformedURLException;
import java.net.URI;
import java.time.Duration;

import static org.junit.jupiter.api.Assertions.assertEquals;

class InventoryBrowserTest {
    @Test
    void displaysStockAfterCheckingAvailability() throws MalformedURLException {
        String seleniumUrl = System.getenv().getOrDefault("SELENIUM_URL", "http://127.0.0.1:4444");
        String fixtureUrl = System.getenv().getOrDefault("FIXTURE_URL", "http://127.0.0.1:8080");
        ChromeOptions options = new ChromeOptions();
        options.addArguments("--headless=new");

        RemoteWebDriver browser = new RemoteWebDriver(URI.create(seleniumUrl).toURL(), options);
        try {
            browser.get(fixtureUrl);
            assertEquals("Stationery inventory", browser.getTitle());

            WebDriverWait wait = new WebDriverWait(browser, Duration.ofSeconds(10));
            wait.until(ExpectedConditions.elementToBeClickable(By.tagName("button"))).click();
            By status = By.cssSelector("[role='status']");
            wait.until(ExpectedConditions.textToBe(status, "Field notebook · 3 in stock"));
        } finally {
            browser.quit();
        }
    }
}
