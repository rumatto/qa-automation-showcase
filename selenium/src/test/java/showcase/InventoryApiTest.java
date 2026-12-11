package showcase;

import io.restassured.http.ContentType;
import org.junit.jupiter.api.Test;

import static io.restassured.RestAssured.given;
import static org.hamcrest.Matchers.equalTo;

class InventoryApiTest {
    private final String fixtureUrl = System.getenv()
            .getOrDefault("FIXTURE_URL", "http://127.0.0.1:8080");

    @Test
    void returnsTheInventoryRecord() {
        given()
            .baseUri(fixtureUrl)
        .when()
            .get("/api/items/notebook")
        .then()
            .statusCode(200)
            .contentType(ContentType.JSON)
            .body("id", equalTo("notebook"))
            .body("name", equalTo("Field notebook"))
            .body("inStock", equalTo(3));
    }

    @Test
    void returnsAnErrorForAnUnknownItem() {
        given()
            .baseUri(fixtureUrl)
        .when()
            .get("/api/items/missing")
        .then()
            .statusCode(404)
            .contentType(ContentType.JSON)
            .body("code", equalTo("item_not_found"));
    }
}
