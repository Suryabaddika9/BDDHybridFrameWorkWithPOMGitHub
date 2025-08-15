Feature: Register Functionality

  @register @dd
  Scenario: Register with mandatory fields
    Given I navigate to register page
    When I enter below details into mandatory fields
          |first_name|last_name|phone_number|password|
          |baddika   |surya    |1234567890  |12345   |
    And I click on continue button
    Then Account should get created

  @register @dd
  Scenario: Register with all fields
    Given I navigate to register page
    When I enter details into all fields
        |first_name|last_name|phone_number|password|
        |baddika   |surya    |1234567890  |12345   |
    And I click on continue button
    Then Account should get created

  @register @dd
  Scenario: Register with duplicate email address
    Given I navigate to register page
    When I enter details into all fields except email field
        |first_name|last_name|phone_number|password|
        |baddika   |surya    |1234567890  |12345   |
    And I enter existing email into email field
    And I click on continue button
    Then Proper warning message informing about duplicate account should get displayed


  @register @dd
  Scenario: Register without providing any details
    Given I navigate to register page
    When I dont enter anything into the fields
    And I click on continue button
    Then proper warning messages for every field should be displayed
