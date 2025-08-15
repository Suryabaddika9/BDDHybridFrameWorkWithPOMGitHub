Feature: Login Functionality

  @login
  Scenario: Login with valid credentials
    Given I navigate to login page
    When I enter valid email address and valid password into the fields
    And I click on the Login button
    Then I should get logged in

  @login
  Scenario: Login with Invalid email and valid password
    Given I navigate to login page
    When I enter Invalid email address and valid password into the fields
    And I click on the Login button
    Then Proper warning message should get displayed

  @login
  Scenario: Login with valid email and Invalid password
    Given I navigate to login page
    When I enter valid email address and Invalid password into the fields
    And I click on the Login button
    Then Proper warning message should get displayed

  @login
  Scenario: Login with Invalid credentials
    Given I navigate to login page
    When I enter Invalid email address and Invalid password into the fields
    And I click on the Login button
    Then Proper warning message should get displayed

  @login
  Scenario: Login without entering any credentials
    Given I navigate to login page
    When I dont enter anything into email and password fields
    And I click on the Login button
    Then Proper warning message should get displayed






