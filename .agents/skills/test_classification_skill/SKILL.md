# Skill: Test Classification

## Description
Categorizes each generated test case to route it to the appropriate execution layer down the line.

## Input
- `Test_Case` (JSON object)

## Output
- `Execution_Type` (string): Must be one of `manual | ui_automation | visual_ui | hybrid`.

## Classification Logic
- `manual`: Requires physical hardware interaction, biometric authentication, or external third-party physical token integration.
- `ui_automation`: Standard functional flow using Playwright/Selenium.
- `visual_ui`: Verifies css, pixels, layout, alignment (triggers `visual_test_detection` heuristic).
- `hybrid`: Combines standard automation with visual snapshot comparisons (e.g., 'Verify the payment modal functionality AND that it maps perfectly to the 400px width Figma spec').
