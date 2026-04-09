# Rule: Visual Test Detection

## Description
Defines the heuristic for identifying when a requirement necessitates visual, layout, or cosmetic testing.

## Detection Heuristics
Flag a requirement for "visual_ui" or "hybrid" classification if it contains mentions of:
- **Dimensions**: pixels, rem, em, width, height, max-width, min-height.
- **Layout & Spacing**: padding, margin, flex, grid, alignment, centered, justified, wrapping.
- **Typography & Colors**: font-size, font-weight, bold, hex codes, RGB, contrast ratio, brand colors.
- **Responsive Nature**: mobile view, desktop, tablet, viewport, breakpoint.
- **Visual States**: hover, active, focus, disabled state, gradient, shadow, transition, animation.

## Action
When flagged:
1. Ensure the `Test_Case_Summary` has `Visual_Requirements_Detected = TRUE`.
2. Generate specific deterministic test cases for verifying these exact CSS/layout constraints.
