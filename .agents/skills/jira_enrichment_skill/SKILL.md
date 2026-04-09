# Skill: Jira Enrichment

## Description
Polls and pulls "Sprint Ready" user stories from the external Jira instance and standardizes them into an internal JSON format.

## Input
- `jql_query` (string): The JQL string to fetch sprint-ready stories.

## Output
- `user_stories` (array): Array of parsed JSON objects containing:
  - `Story_ID` (string)
  - `Title` (string)
  - `Description` (string)
  - `Acceptance_Criteria` (array of strings)
  - `Labels` (array of strings)
  - `Regulatory_Flags` (boolean)

## System Prompt Context
"You are a requirements extraction tool. Read the incoming Jira payload, strip non-essential HTML/formatting, and output a clean JSON object containing the Story ID, Title, Description, and an array of individual Acceptance Criteria. Flag strings that sound like FinTech regulatory requirements."
