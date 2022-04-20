describe("calc flow", () => {
  it("computes net for 3000 brut", () => {
    cy.intercept("POST", "/calc", { fixture: "calc.json" }).as("calc");
    cy.visit("/");
    cy.get("input[type=number]").clear().type("3000");
    cy.contains("Calculer").click();
    cy.wait("@calc");
    cy.contains("Net", { timeout: 10000 }).should("be.visible");
  });
});
