# Feature Specification: Update Task

**Feature Branch**: `1-todo-app`
**Created**: 2025-01-07
**Status**: Draft
**Input**: User description: "Update task (by ID, change title/description) functionality for the Todo In-Memory Python Console App"

## Objective

Enable users to update the title and description of existing tasks by specifying the task ID.

## Requirements

- System MUST accept 'update' command from the command-line interface
- System MUST prompt for the task ID and new title/description
- System MUST validate that the task ID exists before attempting update
- System MUST update the task's title and/or description in memory
- System MUST handle cases where only title or only description is updated

## Acceptance Criteria

1. When user enters 'update' command with valid ID and new details, task is updated successfully
2. When user enters 'update' command with invalid ID, appropriate error message is displayed
3. When user updates only the title, description remains unchanged
4. When user updates only the description, title remains unchanged
5. System displays confirmation message after successfully updating the task

## Edge Cases

- What happens when a user enters a non-existent task ID?
- How does system handle empty or whitespace-only titles/descriptions during update?
- What happens when a user enters very long titles or descriptions?
- How does the system handle special characters in updated titles/descriptions?
- What happens when a user cancels the update operation?