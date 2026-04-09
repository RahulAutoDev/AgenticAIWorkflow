# Skill: Auto Skill Generator

## Description
The core mechanism for the system's self-evolution. Reads a pattern gap identified by the Validator and generates a new `.agents/skills/<new_skill>/SKILL.md` configuration.

## Input
- `Pattern_Description` (string): Provided by the Validator. Includes the missing context (e.g., "Need a skill to specifically parse external open banking API swagger docs when mentioned in the AC").

## Output
- `Skill_Created` (string): Path to the new skill directory.

## Implementation Details
1. Generates a new folder inside `.agents/skills/`.
2. Creates `SKILL.md` with standard Input/Output/System Prompt sections.
3. The new skill is immediately available in the workspace context for the Orchestrator to use in the next run.
