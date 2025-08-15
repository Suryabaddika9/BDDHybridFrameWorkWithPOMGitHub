Feature: Search Functionality

  @search
  Scenario: Search for a valid Product
    Given I got navigated to Home Page
    When I enter valid product into the search box field
    And I Click on Search Button
    Then Valid Product should get displayed in search result

  @search
  Scenario: Search for an invalid Product
    Given I got navigated to Home Page
    When I enter Invalid product into the search box field
    And I Click on Search Button
    Then Proper warning message should get displayed in Search Results

  @search
  Scenario: Search without entering any Product
    Given I got navigated to Home Page
    When I dont enter any product into the search box field
    And I Click on Search Button
    Then Proper warning message should get displayed in Search Results


