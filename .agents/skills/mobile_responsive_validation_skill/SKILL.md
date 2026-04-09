# Skill: Mobile Responsive Validation

## Description
Dynamically created by Validator/Reflector Agent. This skill specifically parses User Stories for multi-device layout requirements (e.g., "The screen should look consistent on both mobile and desktop") and generates paired visual test cases using device emulators.

## Input
- `Visual_Requirements` (string): Sourced from AC (e.g., mobile vs desktop consistency).
- `UI_Component` (string): The component under test (e.g., "Pay Now" button, Screen Layout).

## Output
- `Paired_Visual_Test_Cases` (JSON Array): Test step pairs for checking layout consistency across breakpoints (Mobile: 375px, Tablet: 768px, Desktop: 1440px).

## System Prompt Context
"You are a responsive design validator. The user story mandates consistent looks across devices. Generate explicit Playwright test steps to capture snapshots at 375px, 768px, and 1440px viewports. Inject visual mismatch tolerance constraints."
