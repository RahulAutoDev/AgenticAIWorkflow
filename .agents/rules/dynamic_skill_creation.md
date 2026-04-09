# Rule: Dynamic Skill Creation (Self-Evolution)

## Description
Establishes the criteria and constraints for the system to auto-generate new skills to handle unforeseen patterns.

## Auto-Generation Criteria
Wait for the Validator/Reflector Agent to signal dynamic skill creation. The condition is met when:
1. **Recurring Misses**: The Validator detects the same category of gap in 3 or more user stories (e.g., repeatedly missing a specific API timeout exception case).
2. **New Regulatory Pattern**: A user story introduces a new FinTech compliance constraint (e.g., new PSD2 or GDPR clause) not covered by existing skills.
3. **New UI Component Class**: Introduction of a drastically different component (e.g., fully canvas-based graphs or WebGL elements).

## Creation Protocol
1. Invoke the `auto_skill_generator` skill.
2. The generator must create:
   - A new folder `.agents/skills/<new_skill_name>/`
   - A valid `SKILL.md` inside it, conforming to the standard Input/Output schema and description format.
3. Once generated, dynamically append the new skill to the Validator's or Orchestrator's available toolkit in their context.
